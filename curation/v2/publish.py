"""Sync or publish one review shard. Never run automatically. Explicit --push required."""
from pathlib import Path
import argparse
import os
import random
import re
import subprocess
import sys
import time

from corpus import BRANCH, OWNERS, RESULT, ROOT, must, require_branch
from review import data, records, verify
import ready

REMOTE = re.compile(r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)in-valid-username/hcf-corpus(?:\.git)?/?",re.I)


def run(*args,check=True):
    p=subprocess.run(["git","-C",str(ROOT),*args],capture_output=True,encoding="utf8",errors="replace",
                     env=dict(os.environ,GIT_TERMINAL_PROMPT="0",LC_ALL="C"))
    if check and p.returncode:
        raise ValueError("git "+args[0]+" 失败，请本地检查权限、网络、分支状态及历史深度。未输出远端凭据")
    return p


def git(*args):
    return run(*args).stdout.rstrip("\n")


def paths(*args):
    return {s for s in git(*args).split("\0") if s}


def guard():
    require_branch(ROOT)
    for opts in [[],["--push"]]:
        urls=git("remote","get-url",*opts,"--all","origin").splitlines()
        must(len(urls)==1 and REMOTE.fullmatch(urls[0]),"origin 与指定的 GitHub 私库不符或使用了未知代理，停止推送")
    must(git("rev-parse","--show-toplevel").replace("\\","/").casefold()==ROOT.as_posix().casefold(),"仓库位置不符")
    for name in ("rebase-merge","rebase-apply","MERGE_HEAD","CHERRY_PICK_HEAD"):
        path=ROOT/git("rev-parse","--git-path",name)
        must(not path.exists(),"有未完成的合并或变基")


def fetch():
    git("fetch","--no-tags","origin","refs/heads/"+BRANCH)
    return git("rev-parse","FETCH_HEAD")


def clean():
    return not git("status","--porcelain","-uall")


def allowed_commits(base,allowed):
    must(not git("rev-list","--merges",base+"..HEAD"),"有其他合并提交，停止")
    for sha in git("rev-list",base+"..HEAD").splitlines():
        touched=paths("diff-tree","--no-commit-id","-r","--name-only","--no-renames","-z",sha)
        must(touched and touched<=allowed,"待推送历史包含其他范围的修改")
        must(not git("diff-tree","-r","--no-renames","--diff-filter=D",sha),"禁止删除审校结果")


def publish(owner,sync=False):
    guard()
    prefix=(RESULT/owner).relative_to(ROOT).as_posix()+"/"
    if sync:
        must(clean(),"工作区有未提交内容，请先检查和保存")
        remote=fetch()
        must(git("merge-base","HEAD",remote)==git("rev-parse","HEAD"),"本地有分叉或历史过浅，不能快进")
        git("merge","--ff-only",remote)
        print("同步完成",remote)
        return
    files,queue=data([owner])
    allowed={prefix+job+".jsonl" for job in files}
    allowed.update(prefix+ready.relative(f).as_posix() for group in files.values() for f in group)
    must(not git("diff","--cached","--name-only"),"暂存区非空，先检查")
    dirty=paths("diff","--name-only","--no-renames","-z") | paths("ls-files","--others","--exclude-standard","-z")
    must(dirty<=allowed and all((ROOT/p).is_file() and not (ROOT/p).is_symlink() for p in dirty),
         "仅允许当前分片结果，禁止删除、改名、改原稿或提交未知文件")
    for attempt in range(5):
        remote=fetch()
        base=git("merge-base","HEAD",remote)
        allowed_commits(base,allowed)
        newer=paths("diff","--name-only","--no-renames","-z",base,remote)
        must(not(newer & allowed),"远端同一分片已有新结果，暂停并核对，勿覆盖")
        must(all(p.startswith("curation/v2/results/") for p in newer),"规则、原稿或其他文件已经变化，先人工核对版本")
        seen=records(files,queue,[owner])
        verify(files,queue,seen,[owner])
        for name in (prefix+job+".jsonl" for job in files):
            if (ROOT/name).exists() and not run("cat-file","-e",remote+":"+name,check=False).returncode:
                import json
                previous={json.loads(s)["id"] for s in git("show",remote+":"+name).splitlines()}
                must(previous<=seen.keys(),"不得删除已审页")
        if dirty:
            git("add","--",*sorted(dirty))
            if git("diff","--cached","--name-only"):
                git("commit","-m",f"review(v2): {owner} | {len(seen)} pages checked")
            dirty=set()
        must(clean(),"提交后工作区不干净，停止")
        if git("rev-parse","HEAD")==base:
            print("没有待推送提交")
            return
        if base!=remote:
            result=run("rebase","--onto",remote,base,check=False)
            if result.returncode:
                run("rebase","--abort",check=False)
                raise ValueError("变基失败，保留原提交并检查，禁止强推")
        allowed_commits(remote,allowed)
        must(clean(),"推送前工作区异常")
        head=git("rev-parse","HEAD")
        require_branch(ROOT)
        sent=run("push","--porcelain","origin","HEAD:refs/heads/"+BRANCH,check=False)
        if not sent.returncode:
            after=fetch()
            must(run("merge-base","--is-ancestor",head,after,check=False).returncode==0,"推送返回成功，尚未在远端复核")
            print("已核实",BRANCH,"包含",head,"分片",owner,"已存页",len(seen))
            return
        detail=(sent.stdout+sent.stderr).lower()
        must(any(m in detail for m in ("non-fast-forward","fetch first","is at","stale info")),
             "远端拒绝推送，请保留本地提交并使用平台分支交付或补丁。勿输出凭据或强推")
        time.sleep(random.uniform(0.6,1.8)*(attempt+1))
    raise ValueError("并发重试已达 5 次，保留提交，稍后续推")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent",choices=OWNERS)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--sync",action="store_true")
    mode.add_argument("--push",action="store_true")
    args=parser.parse_args()
    try:
        publish(args.agent,args.sync)
    except (ValueError,OSError,KeyError,TypeError) as exc:
        sys.exit("STOP "+str(exc))
