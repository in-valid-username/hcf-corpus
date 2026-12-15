"""HCF v2. Python 3.10+ standard library. No network or model API calls."""
import argparse
from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import re
import sys
import tempfile

from corpus import (BASE, HOME, OWNERS, PLAN, RESULT, ROOT, STAGES, compile_part, digest,
                    encode, keyhash, must, pages, read_source, tsv, validate, require_branch, BOUNDED)
import ready


def render(job, n, blocks, hints):
    page=blocks[n-1]
    out=[f"{job} 页 {n}/{len(blocks)} | H 主播 U 网友 P 微博 | + 同一原段续片 | * 线索"]
    if n>1 and page[0].role!="P":
        out.append("只读上文 " + " / ".join(u.role+" "+u.text[-190:] for u in blocks[n-2][-2:]))
    for i,u in enumerate(page,1):
        suffix="+" if u.offset else ""
        hx=hints.get(u.key,"")
        tag=(" *"+hx) if hx and (not u.offset or i==1) else ""
        prefix=(u.key[0][5:-3]+" ") if u.role=="P" and not u.offset else ""
        text=u.text.replace("\n","↵")
        out.append(f"{i}{u.role}{suffix}{tag} {prefix}{text}")
    if n<len(blocks) and page[-1].role!="P":
        out.append("只读下文 " + " / ".join(u.role+" "+u.text[:190] for u in blocks[n][:2]))
    return "\n".join(out)


def path_for(owner,job):
    p=RESULT / owner / (job+".jsonl")
    must(p.resolve()==p and p.is_relative_to(RESULT / owner),"结果路径或符号链接异常")
    return p


def data(owners):
    files=defaultdict(list)
    ownership={}
    sources=set()
    for f in tsv(PLAN/"files.tsv"):
        src,job,owner=f["source"],f["job"],f["agent"]
        must(src not in sources and owner in OWNERS and
             re.fullmatch(r"(live|blog|incompleted)/[0-9_xA-Z-]+\.md",src), "原稿清单冲突")
        must(re.fullmatch(r"(live|blog|incompleted)/[a-zA-Z0-9_x-]+",job), "任务路径异常")
        sources.add(src)
        must(ownership.setdefault(job,owner)==owner,"任务归属冲突")
        if owner in owners:
            files[job].append(f)
    must(len(sources)==1056, "原稿总数异常")
    queue={}
    for owner in owners:
        for p in tsv(PLAN/(owner+".tsv")):
            q=p["id"]
            must(q not in queue and q.startswith(owner+"-") and ownership[p["job"]]==owner
                 and p["stage"] in STAGES, "队列或分工冲突")
            queue[q]=p
    return files,queue


def records(files,queue,owners):
    seen={}
    allowed=set()
    for job,rows in files.items():
        f=path_for(rows[0]["agent"],job)
        allowed.add(f)
        allowed.update(ready.output_path(RESULT,row) for row in rows)
        if not f.exists():
            continue
        for line in f.read_text(encoding="utf8").splitlines():
            r=json.loads(line)
            q=r["id"]
            must(q in queue and q not in seen and queue[q]["job"]==job, f"重复或错派页 {q}")
            must(r["sha256"]==queue[q]["sha256"] and set(r)=={"id","sha256","check","ops"}, f"页版本或字段错误 {q}")
            seen[q]=r
    for owner in owners:
        here=RESULT/owner
        if here.exists():
            must(all(p in allowed for p in here.rglob("*") if not p.is_dir()),"结果中出现未分配文件")
    return seen


def get_hints():
    return {(h["source"],int(h["line"]),int(h["part"])):h["hint"] for h in tsv(PLAN/"hints.tsv")}


def eligible(p,stage):
    return STAGES.index(p["stage"])<=STAGES.index(stage)


def first(queue,seen,stage):
    if stage in ("train","all"):
        # A complete run proceeds in physical page order within each source.
        rank={"train":0,"validation":1,"test":2,"quarantine":3}
        return min((q for q,p in queue.items() if eligible(p,stage) and q not in seen),
                   key=lambda q:(rank[queue[q]["split"]],queue[q]["job"].split("/")[0]!="live",
                                 queue[q]["job"],int(queue[q]["page"])),default=None)
    return next((q for q,p in queue.items() if eligible(p,stage) and q not in seen),None)


def view(q,files,queue):
    p=queue[q]
    n,job=int(p["page"]),p["job"]
    blocks=list(pages(files[job]))
    sha=keyhash(job,n,blocks[n-1])
    must(sha==p["sha256"],"页哈希异常")
    return p,blocks,n,sha


def continuity(q, queue, seen, blocks):
    """Make same-part page transitions and carried structural actions visible."""
    p=queue[q]
    n=int(p["page"])
    page=blocks[n-1]
    same={int(row["page"]):qid for qid,row in queue.items() if row["job"]==p["job"]}
    notes=[]
    if page[0].offset:
        mode="auto"
        unknown=False
        for prior in range(1,n):
            b=blocks[prior-1]
            if b[-1].key!=page[0].key:
                continue
            record=seen.get(same[prior])
            if not record:
                unknown=True
                continue
            decisions=validate(dict(check=record["check"],ops=record["ops"]),b)
            for k,pos,kind,why,extra in sorted(decisions,key=lambda a:a[1]):
                if k==page[0].key and kind!="fix" and kind not in BOUNDED:
                    mode=kind
        notes.append("同原段前页 "+same[n-1]+"，上次已标状态 "+mode+("，仍有未审前文" if unknown else ""))
    if n<len(blocks) and blocks[n][0].offset:
        notes.append("末段跨页，最后一个结构动作会延至 "+same[n+1]+" 的同一原段，请检查交界")
    return notes


def atomic(path,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=str(path.parent))
    try:
        with os.fdopen(fd,"w",encoding="utf8",newline="\n") as f:
            for row in rows:
                f.write(encode(row)+"\n")
        os.replace(tmp,path)
    finally:
        Path(tmp).unlink(missing_ok=True)


def save(ticket,owner,stage,files,queue,seen,revise=False):
    require_branch(ROOT)
    locks()
    q,short=ticket.rsplit(".",1)
    must(q in queue and q.startswith(owner+"-"),"禁止操作其他分片")
    if revise:
        must(q in seen,"修订仅限已存页")
    else:
        must(q==first(queue,seen,stage),"只可顺序保存当前阶段下一页，不能跳页或覆盖")
    p,blocks,n,sha=view(q,files,queue)
    must(short==sha[:12],"票号不符，请重读原页")
    obj=json.load(sys.stdin)
    validate(obj,blocks[n-1])
    seen[q]=dict(id=q,sha256=sha,**obj)
    job=p["job"]
    rows=[seen[i] for i in queue if i in seen and queue[i]["job"]==job]
    group=ready.group_pages(queue,job)
    generated=[]
    if len(rows)==len(group):
        generated=list(ready.compile_job(files[job],group,seen,ready.old_exclusions()))
    atomic(path_for(owner,job),sorted(rows,key=lambda r:int(queue[r["id"]]["page"])))
    for file,samples in generated:
        atomic(ready.output_path(RESULT,file),samples)
    if generated:
        print("已生成 JSONL",len(generated),"份，样本",sum(len(items) for _,items in generated))
    print("已存",q,"动作",len(obj["ops"]),"本阶段下一页",first(queue,seen,stage) or "已完成")


def locks():
    spec=json.loads((PLAN/"lock.json").read_text("utf8"))
    must(spec["base"]==BASE,"原稿基线不符")
    for name,sha in spec["files"].items():
        must(digest((PLAN/name).read_bytes())==sha,"分工或线索清单已变动 "+name)
    names={p.relative_to(ROOT).as_posix() for sub in ["live","blog","incompleted"]
           for p in (ROOT/sub).rglob("*.md")}
    must(names=={f["source"] for f in tsv(PLAN/"files.tsv")},"原稿范围已变动")


def verify(files,queue,seen,owners,fp=None,subset="all"):
    locks()
    if set(owners)==set(OWNERS) and RESULT.exists():
        must(all(p.name in OWNERS and p.is_dir() for p in RESULT.iterdir()),"包含未分配的结果目录")
    by_job=defaultdict(dict)
    for q,p in queue.items():
        n=int(p["page"])
        group=by_job[p["job"]]
        must(n not in group,"重复页")
        group[n]=q
    totals=Counter()
    old={(r["source"],int(r["line"]),int(r["part"])):r["exclude"].split(",")
         for r in tsv(PLAN/"hints.tsv") if r["exclude"]}
    posts=defaultdict(set)
    for job,rows in sorted(files.items()):
        group=by_job[job]
        actions=defaultdict(list)
        count=0
        for n,page in enumerate(pages(rows),1):
            count+=1
            q=group[n]
            must(keyhash(job,n,page)==queue[q]["sha256"],"分页版本不符 "+q)
            if q in seen:
                r=seen[q]
                for action in validate(dict(check=r["check"],ops=r["ops"]),page):
                    actions[action[0]].append(action)
                    totals["op_"+action[2]]+=1
        must(count==len(group),"分页覆盖异常 "+job)
        totals["ready_files"]+=ready.verify_generated(RESULT,rows,group,seen,old)
        totals["files"]+=len(rows)
        totals["pages"]+=count
        if fp is None:
            continue
        for f in rows:
            split=f["split"]
            if subset!="all" and split!="train":
                continue
            for line,part,role,s in read_source(f):
                key=(f["source"],line,part)
                for record in compile_part(key,role,s,actions.get(key,[]),split,old.get(key,[]),posts[split]):
                    fp.write(encode(record)+"\n")
                    totals["exported"]+=1
                    totals["excluded"]+=bool(record["exclude"])
    totals["reviewed"]=len(seen)
    return dict(totals)


def audit(queue,seen):
    """Repeatable audit sample, including quiet pages, and all high-risk edits."""
    for q,p in queue.items():
        if q not in seen:
            continue
        ops=seen[q]["ops"]
        high=any(op[1] in ("user","host","fix","hold","gift","keep") for op in ops)
        if p["stage"]=="pilot" or high or len(ops)>=10 or int(p["sha256"][:8],16)%100<5:
            why="pilot" if p["stage"]=="pilot" else "risk" if high else "dense" if len(ops)>=10 else "sample"
            print(q,why,p["job"],p["page"],len(ops),sep="\t")


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest="cmd",required=True)
    for cmd in ("status","check","next","save","revise","audit"):
        sp=sub.add_parser(cmd)
        if cmd in ("save","next","revise"):
            sp.add_argument("agent",choices=OWNERS)
        else:
            sp.add_argument("agent",choices=OWNERS,nargs="?")
        if cmd in ("save","revise"):
            sp.add_argument("ticket")
        if cmd in ("save","next","check"):
            sp.add_argument("--stage",choices=STAGES,default="pilot")
        if cmd=="check":
            sp.add_argument("--complete",action="store_true")
    sub.add_parser("show").add_argument("id")
    exp=sub.add_parser("trace",help="仅供逐段溯源，含隔离文本，禁止用于训练")
    exp.add_argument("output",type=Path)
    exp.add_argument("--stage",choices=STAGES,default="train")
    args=ap.parse_args()
    agent=getattr(args,"agent",None)
    if args.cmd=="show":
        agent=args.id.split("-")[0]
        must(agent in OWNERS,"页号无效")
    owners=(agent,) if agent else OWNERS
    files,queue=data(owners)
    seen=records(files,queue,owners)
    stage=getattr(args,"stage","pilot")
    if args.cmd=="status":
        for a in owners:
            rows=[(q,p) for q,p in queue.items() if q.startswith(a+"-")]
            print(a,*[f"{s}={sum(q in seen for q,p in rows if eligible(p,s))}/{sum(eligible(p,s) for q,p in rows)}"
                       for s in STAGES])
    elif args.cmd in ("next","show"):
        q=args.id if args.cmd=="show" else first(queue,seen,stage)
        if not q:
            print("DONE",agent,stage)
            return
        p,blocks,n,sha=view(q,files,queue)
        print(q,p["stage"],p["split"])
        neighbors=ready.group_pages(queue,p["job"])
        print("同稿前页",neighbors.get(n-1,"无"),"同稿后页",neighbors.get(n+1,"无"))
        for note in continuity(q,queue,seen,blocks):
            print(note)
        print(render(p["job"],n,blocks,get_hints()))
        if q in seen:
            print("已存",encode(seen[q]))
        print("END",q+"."+sha[:12])
    elif args.cmd in ("save","revise"):
        save(args.ticket,agent,stage,files,queue,seen,args.cmd=="revise")
    elif args.cmd=="audit":
        audit(queue,seen)
    elif args.cmd=="check":
        print(encode(verify(files,queue,seen,owners)))
        if args.complete:
            must(first(queue,seen,stage) is None,"阶段未完成，下一页 "+str(first(queue,seen,stage)))
    elif args.cmd=="trace":
        must(first(queue,seen,stage) is None,"当前阶段尚未全部完成")
        out=args.output.resolve()
        must(not out.is_relative_to(ROOT) and not out.exists(),"输出应在仓库外，禁止覆盖")
        if stage!="all":
            must(all(eligible(queue[q],stage) for q in seen if queue[q]["split"]=="train"),
                 "已有更后阶段的训练页，请检出目标阶段的快照或完成后续阶段")
        with tempfile.NamedTemporaryFile(mode="w",encoding="utf8",newline="\n",delete=False,dir=out.parent) as fp:
            tmp=Path(fp.name)
            try:
                summary=verify(files,queue,seen,owners,fp,stage)
            except BaseException:
                fp.close()
                tmp.unlink(missing_ok=True)
                raise
        tmp.rename(out)
        print(encode(summary))
        print("阶段",stage,"sha256",digest(out.read_bytes()))


if __name__=="__main__":
    try:
        main()
    except (ValueError,KeyError,TypeError,IndexError,OSError) as e:
        sys.exit("ERROR "+str(e))
