"""After review, build offline Qwen3 inputs with the project's locked Windows tokenizer."""
import argparse
from collections import Counter
from contextlib import ExitStack
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import ready
import review
from corpus import BRANCH, HOME, OWNERS, PLAN, ROOT, digest, encode, must, require_branch

BASELINE_MANIFEST="530bc14d9ebbf56e8b0d54d566a43e567ba689251b8e9f0923ae8c8928813347"
TOKEN_MODEL="Qwen/Qwen3-1.7B"
TOKEN_REVISION="70d244cc86ccca08cf5af4e1e306ecf908b1ad5e"


def read(path):
    return json.loads(path.read_text("utf8"))


def setup(project):
    from huggingface_hub import snapshot_download
    from transformers import AutoTokenizer
    v1=project/"data/hcf-v1/manifest.json"
    must(digest(v1.read_bytes())==BASELINE_MANIFEST,"旧语料基线已改变")
    manifest=read(v1)
    script=project/"scripts/prepare_hcf.py"
    must(digest(script.read_bytes())==manifest["script_sha256"],"v1 构窗程序已改变")
    spec=importlib.util.spec_from_file_location("frozen_v1_windows",script)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    model=read(project/"configs/qwen3-1.7b.lock.json")
    old=read(project/"configs/qwen3-0.6b.lock.json")
    must((model["repo_id"],model["revision"])==(TOKEN_MODEL,TOKEN_REVISION),"基座版本不同")
    snap=Path(snapshot_download(TOKEN_MODEL,revision=TOKEN_REVISION,local_files_only=True))
    for name in ("tokenizer.json","tokenizer_config.json","merges.txt","vocab.json"):
        must(model["files"][name]==old["files"][name] and
             digest((snap/name).read_bytes())==model["files"][name]["sha256"],"分词器不兼容")
    tok=AutoTokenizer.from_pretrained(snap,local_files_only=True,trust_remote_code=False)
    must(digest(tok.get_chat_template().encode())==old["chat_template_sha256"]==model["chat_template_sha256"],
         "聊天模板不一致")
    return module.Windows,tok,manifest


def messages(item,with_events):
    k=item["kind"]
    if k=="chat":
        batch=item["messages"]
        must(len(batch)>0 and len(batch)%2==0 and all(m["role"]==("user" if i%2==0 else "assistant")
             for i,m in enumerate(batch)),"对话须为完整问答")
    elif k=="gift_event":
        if not with_events:return []
        must(item["event"]=="gift_received","未知事件")
        # A visible machine event tag for an optional experiment. Never an invented quote.
        batch=[dict(role="user",content="[直播事件] 收到观众赠礼"),dict(role="assistant",content=item["text"])]
    else:
        must(k in ("blog","monologue"),"未知样本")
        batch=[dict(role="post" if k=="blog" else "assistant",content=item["text"])]
    return [dict(text=m["content"],line=i,part=1,role=m["role"],exclude=[])
            for i,m in enumerate(batch,1)]


def build(items,out,project,with_events=False,separate=False):
    Windows,tok,baseline=setup(project)
    out.mkdir(exist_ok=False)
    (out/"tokens").mkdir()
    (out/"sft").mkdir()
    stats=Counter()
    by_kind=Counter()
    seen=set()
    with ExitStack() as stack:
        def writer(p):
            return stack.enter_context((out/p).open("x",encoding="utf8",newline="\n"))
        sink=writer("tokens/train.jsonl")
        win=Windows(tok,baseline["config"],sink,stats)
        sets={label:writer(f"sft/{label}.jsonl") for label in ready.LABEL}
        for obj in items:
            key=obj["source"]+"#"+obj["id"]
            must(obj["split"]=="train" and key not in seen,"跨分区或重复来源 "+key)
            seen.add(key)
            payload=encode(obj)+"\n"
            sets[obj["kind"]].write(payload)
            by_kind[obj["kind"]]+=1
            if separate:
                source=Path(obj["source"])
                must(source.parent.name in ("live","blog") and Path(obj["id"]).name==obj["id"],"非法样本名")
                path=out/"samples"/source.parent.name/source.stem/(obj["id"]+".jsonl")
                path.parent.mkdir(parents=True,exist_ok=True)
                with path.open("x",encoding="utf8",newline="\n") as f:f.write(payload)
            batch=messages(obj,with_events)
            if batch:
                win.document(key,batch)
    must(stats["windows"]>0,"没有可训练的窗口")
    summary=dict(branch=BRANCH,plan=digest((PLAN/"lock.json").read_bytes()),model=TOKEN_MODEL,
                 model_revision=TOKEN_REVISION,source_manifest=BASELINE_MANIFEST,with_event_tag=with_events,
                 sample_counts=dict(by_kind),splits={"train":dict(stats)},
                 files_sha256={p.relative_to(out).as_posix():digest(p.read_bytes())
                            for d in ("sft","tokens") for p in sorted((out/d).glob("*.jsonl"))})
    return summary


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project",required=True,type=Path)
    parser.add_argument("--output",required=True,type=Path)
    parser.add_argument("--separate",action="store_true",help="额外输出逐条样本文件")
    parser.add_argument("--with-gift-events",action="store_true",help="启用单独的机器事件条件，默认只保存无原话赠礼")
    args=parser.parse_args()
    require_branch(ROOT)
    out=args.output.resolve()
    must(not out.exists() and not out.is_relative_to(ROOT) and out.parent.is_dir(),"输出选仓库外的新目录")
    def git(*args):return subprocess.check_output(["git","-C",str(ROOT),*args],text=True).strip()
    head=git("rev-parse","HEAD")
    must(not git("status","--porcelain"),"请先固定干净的已审提交")
    files,queue=review.data(OWNERS)
    seen=review.records(files,queue,OWNERS)
    must(review.first(queue,seen,"train") is None,"训练区尚未完整审校")
    review.verify(files,queue,seen,OWNERS)
    def items():
        for f in sorted((f for group in files.values() for f in group if f["split"]=="train"),key=lambda f:f["source"]):
            p=ready.output_path(review.RESULT,f)
            with p.open(encoding="utf8") as stream:
                for line in stream:
                    o=json.loads(line)
                    must(o["source"]==f["source"],"来源错位")
                    yield o
    with tempfile.TemporaryDirectory(dir=out.parent) as folder:
        stage=Path(folder)/"build"
        m=build(items(),stage,args.project.resolve(),args.with_gift_events,args.separate)
        must(git("rev-parse","HEAD")==head and not git("status","--porcelain"),"构建时仓库发生变更")
        m["revision"]=head
        (stage/"manifest.json").write_text(encode(m)+"\n",encoding="utf8",newline="\n")
        stage.rename(out)
        print(encode(m["splits"]))

if __name__=="__main__":
    try:main()
    except (OSError, ValueError, KeyError) as e:sys.exit("STOP "+str(e))
