"""Generate deterministic, source-aligned SFT JSONL using reviewed pages only."""
from collections import Counter, defaultdict
from pathlib import Path
import re
from corpus import PLAN, compile_part, encode, keyhash, must, pages, read_source, tsv, validate

LABEL={"chat":"call","monologue":"solo","gift_event":"gift","blog":"post"}


def relative(f):
    return Path("ready") / f["split"] / Path(f["source"]).with_suffix(".jsonl")


def output_path(result,f):
    path=result/f["agent"]/relative(f)
    must(path.resolve()==path and path.is_relative_to(result/f["agent"]),"数据目标路径异常")
    return path


def old_exclusions():
    return {(h["source"],int(h["line"]),int(h["part"])):h["exclude"].split(",")
            for h in tsv(PLAN/"hints.tsv") if h["exclude"]}


def assemble(file, stream):
    """Group turns within true caller boundaries. An incidental event is transparent to the caller."""
    out=[]
    active=[]
    solo=[]
    counts=Counter()
    stem=Path(file["source"]).stem

    def emit(kind,**data):
        counts[kind]+=1
        tag=f"{stem}__{LABEL[kind]}_{counts[kind]:04}"
        out.append(dict(id=tag,kind=kind,source=file["source"],split=file["split"],**data))

    def flush():
        if active and active[-1][0]=="user":
            active.pop()  # orphan user text remains in the source; never invent a reply
        if active:
            must(len(active)%2==0 and all(t[0]==("user" if i%2==0 else "assistant")
                 for i,t in enumerate(active)),"角色次序异常")
            emit("chat",messages=[{"role":role,"content":s} for role,s,_,_ in active],
                 refs=[refs for _,_,refs,_ in active],
                 gift_reply_turns=[(i+1)//2 for i,t in enumerate(active) if t[3]])
        active.clear()
        if solo:
            emit("monologue",text="".join(t[0] for t in solo),refs=[t[1] for t in solo])
            solo.clear()

    def append(role,text,ref,reply=False):
        if active and active[-1][0]==role:
            active[-1][1]+=text
            active[-1][2].append(ref)
            active[-1][3]|=reply
        else:
            active.append([role,text,[ref],reply])

    for r in stream:
        ref=[r["line"],r["part"],r["start"],r["end"]]
        if r["reset_before"] or r["exclude"]:
            flush()
        if r["exclude"] or file["split"]=="quarantine":
            continue
        role,s=r["role"],r["text"]
        if r.get("mark")=="aside":
            if r["detail"]=="gift":
                # Retain the exact utterance. No invented sender, gift name, or user turn.
                emit("gift_event",event="gift_received",text=s,refs=[ref])
            continue
        if role=="post":
            flush()
            emit("blog",text=s,refs=[ref])
        elif role=="user":
            if solo:flush()
            append("user",s,ref)
        elif role=="assistant":
            reply=r.get("mark")=="gift"
            if reply:
                must(active and not solo, f"{file['source']} L{r['line']}.{r['part']} 谢礼缺少同场网友触发，复核 gift/reply")
            if r["solo"] or not active:
                if active:flush()
                solo.append((s,ref))
            else:
                append("assistant",s,ref,reply)
        else:
            raise ValueError("未知角色")
    flush()
    out.sort(key=lambda row:row["refs"][0][0] if row["kind"]=="chat" else row["refs"][0])
    return out


def compile_job(files,group,seen,old):
    actions=defaultdict(list)
    for n,block in enumerate(pages(files),1):
        qid=group[n]
        r=seen[qid]
        must(keyhash(files[0]["job"],n,block)==r["sha256"],"已审页与原稿冲突 "+qid)
        for action in validate(dict(check=r["check"],ops=r["ops"]),block):
            actions[action[0]].append(action)
    posts=set()
    for f in files:
        def stream():
            for line,part,role,s in read_source(f):
                key=(f["source"],line,part)
                yield from compile_part(key,role,s,actions[key],f["split"],old.get(key,[]),posts)
        yield f,assemble(f,stream())


def group_pages(queue,job):
    return {int(p["page"]):q for q,p in queue.items() if p["job"]==job}


def verify_generated(result,files,group,seen,old):
    if not all(q in seen for q in group.values()):
        for f in files:
            must(not output_path(result,f).exists(),"未完整审阅的原稿出现训练文件")
        return 0
    for f,items in compile_job(files,group,seen,old):
        p=output_path(result,f)
        expected="".join(encode(o)+"\n" for o in items).encode("utf8")
        must(p.is_file() and p.read_bytes()==expected,f"应重建或核对 {p.name}，生成结果缺失或被改动")
    return len(files)
