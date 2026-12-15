"""Read pinned Markdown, paginate without altering text, and compile sparse decisions."""
from collections import defaultdict
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import csv
import json
import re
import subprocess

HOME = Path(__file__).resolve().parent
ROOT = HOME.parents[1]
PLAN = HOME / "plan"
RESULT = HOME / "results"
BASE = "3aa31df902858f7adb2fcb0c75dfc84e63a0b690"
OWNERS = tuple(f"A{i:02}" for i in range(1, 9))
BRANCH = "curation/v2-dialogue"
STAGES = ("pilot", "focus", "train", "all")
TAG = re.compile(r"(户晨风|某网友)：")
FENCE = re.compile(r"^" + chr(96)*3 + r"[ \t]*\n(.*?)^" + chr(96)*3 + r"[ \t]*$", re.M | re.S)
LINK = re.compile(r"https?://t\.cn/[A-Za-z0-9]+")
IDENT = re.compile(r"\d{7}|[\w.+-]+@[\w.-]+\.\w+|https?://|<\||</?think>|[\x00-\x1f]")
WHY = {
    "cut": "switch topic disconnect replay",
    "solo": "topic monologue read switch",
    "skip": "ad equipment noise artifact empty",
    "gift": "reply",
    "aside": "gift equipment",
    "keep": "repeat",
    "hold": "speaker replay privacy unclear truncated quote pairing duplicate",
    "user": "speaker switch",
    "host": "speaker",
    "resume": "original",
    "fix": "asr typo",
}
ROLE = {"H":"assistant", "U":"user", "P":"post"}
BOUNDED = {"gift","aside","keep"}


def require_branch(root):
    head = subprocess.run(["git","-C",str(root),"branch","--show-current"],
                          capture_output=True, text=True, encoding="utf8")
    must(not head.returncode and head.stdout.strip()==BRANCH,"只允许在 "+BRANCH+" 写入，当前工作区不符")


def must(ok, message):
    if not ok:
        raise ValueError(message)


def encode(v):
    return json.dumps(v, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def tsv(file):
    with file.open(encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f, delimiter="\t")


def digest(data):
    return sha256(data).hexdigest()


def read_source(file):
    path = ROOT / file["source"]
    raw = path.read_bytes()
    must(digest(raw) == file["sha256"], f"原稿哈希不一致 {file['source']}，先检查换行或分支")
    text = raw.decode("utf-8-sig")
    if file["source"].startswith("blog/"):
        matches = FENCE.findall(text)
        must(len(matches)==1 and text.lstrip().startswith("**微博正文**"), "微博围栏格式异常")
        yield 3, 1, "P", matches[0].strip()
        return
    for n, line in enumerate(text.splitlines(),1):
        s = line.strip()
        if not s:
            continue
        tags = list(TAG.finditer(s))
        must(tags and tags[0].start()==0, f"说话人异常 {path.name} L{n}")
        for i,m in enumerate(tags):
            end = tags[i+1].start() if i+1 < len(tags) else len(s)
            yield n, i+1, ("H" if m[1]=="户晨风" else "U"), s[m.end():end].strip()


@dataclass(frozen=True)
class Unit:
    key: tuple
    role: str
    offset: int
    text: str


def units(files):
    for f in files:
        count = 0
        for n,part,r,s in read_source(f):
            count += 1
            k = (f["source"], n, part)
            start = 0
            while len(s)-start > 430:
                block = s[start:start+430]
                stop = max(block.rfind(c) for c in "。！？；\n")
                if stop < 255:
                    stop = max(block.rfind(c) for c in "，、… ")
                size = stop+1 if stop>=255 else 430
                yield Unit(k,r,start,s[start:start+size])
                start += size
            yield Unit(k,r,start,s[start:])
        must(count==int(f["records"]), f"段数不符 {f['source']}")


def pages(files):
    page, size = [], 0
    for u in units(files):
        cost = len(u.text) + (33 if u.role=="P" else 8)
        if page and size+cost > 4100:
            yield page
            page, size = [], 0
        page.append(u)
        size += cost
    if page:
        yield page


def keyhash(job, number, page):
    payload = [job, number, [[*u.key,u.role,u.offset,u.text] for u in page]]
    return digest(encode(payload).encode("utf8"))


def unique(text, anchor):
    pos = text.find(anchor)
    must(pos >= 0 and text.find(anchor,pos+1) < 0, "锚点须在该编号小段中原样且仅出现一次")
    return pos


def validate(obj, page):
    must(type(obj)==dict and set(obj)=={"check","ops"}, "只接收 check 和 ops")
    chk, ops = obj["check"], obj["ops"]
    must(type(chk)==list and len(chk)==2 and type(chk[0])==int and 1<=chk[0]<=len(page),
         "check 须指向本页有效编号")
    must(type(chk[1])==str and 4<=len(chk[1].strip())<=48 and not IDENT.search(chk[1]),
         "check 写 4 到 48 字匿名核对理由，去掉联系方式和控制符")
    must(type(ops)==list, "ops 必须为数组")
    found, fixes, result, bounded = set(), defaultdict(list), [], defaultdict(list)
    for op in ops:
        must(type(op)==list and 3<=len(op)<=5, f"动作格式错误，序号 {len(result)+1}")
        i, kind, why, *extra = op
        must(type(i)==int and 1<=i<=len(page), "动作编号越界")
        must(all(type(x)==str for x in op[1:]) and kind in WHY and why in WHY[kind].split(),
             f"动作或原因不在白名单，编号 {i}")
        must(len(extra)==2 if kind=="fix" else len(extra)<=(2 if kind in BOUNDED else 1), f"参数个数错误 {i}")
        u = page[i-1]
        must(u.role!="P" or kind in ("hold","skip","fix"), "微博禁止伪造角色和问答")
        must(kind!="solo" or u.role=="H", "只有主播可独白")
        must((kind,u.role) not in (("user","U"),("host","H")), "角色未变")
        pos = u.offset
        if kind in BOUNDED:
            must(kind=="keep" or u.role=="H" or u.offset or any(o[:3]==[i,"host","speaker"] for o in ops if type(o)==list),
                 "谢礼、插播只允许标在主播实际发言内")
            for anchor in extra:
                must(1<=len(anchor)<=40 and anchor.strip() and not IDENT.search(anchor),"区间锚点须为安全原文短语")
            if extra and extra[0]!="^":
                pos+=unique(u.text,extra[0])
            stop=u.offset+(unique(u.text,extra[1]) if len(extra)==2 else len(u.text))
            must(stop>pos,"区间终点必须在起点之后")
            bounded[u.key].append((pos,stop))
            result.append((u.key,pos,kind,why,[stop]))
            continue
        if extra:
            a = extra[0]
            must(1<=len(a)<=40 and a.strip() and not IDENT.search(a), "锚点长度 1–40，禁止复制隐私、链接或控制符")
            pos += unique(u.text,a)
        if kind=="fix":
            a,b = extra
            must(a!=b and b.strip() and max(len(a),len(b))<=24 and abs(len(a)-len(b))<=4
                 and not IDENT.search(b) and not TAG.search(b) and not TAG.search(a)
                 and re.findall(r"[\dXx]+",a)==re.findall(r"[\dXx]+",b),
                 f"仅允许局部勘误，不得改变数字、占位、标签或新增隐私 {i}")
            must(max(len(a),len(b))-sum(1 for x,y in zip(a,b) if x==y)<=6 or
                 (abs(len(a)-len(b))<=2 and len(set(a)^set(b))<=3), "勘误范围太长")
            fixes[u.key].append((pos,pos+len(a)))
        else:
            must((u.key,pos) not in found, "同一位置只能有一种结构动作")
            found.add((u.key,pos))
        result.append((u.key,pos,kind,why,extra))
    for k, spans in bounded.items():
        prev=-1
        for a,b in sorted(spans):
            must(a>=prev and all(not(a<x<b) for key,x in found if key==k),"区间相交或跨越结构动作")
            found.add((k,a))
            found.add((k,b))
            prev=b
    for k, spans in fixes.items():
        prev = -1
        for a,b in sorted(spans):
            must(a>=prev and all(not(a<x<b) for key,x in found if key==k), "勘误范围交叉或跨断点")
            prev=b
    return result


def compile_part(key, role, text, actions, split, old, seen_posts):
    """Offsets are in the trimmed original part, before edits. All state ends at this part."""
    cuts, fixes, intervals = {}, [], {}
    for _, pos, action, reason, extra in actions:
        if action=="fix":
            fixes.append((pos,extra[0],extra[1]))
        elif action in BOUNDED:
            intervals[pos]=(extra[0],action,reason)
        else:
            cuts[pos]=(action,reason)
    starts = sorted({0,*cuts,*intervals,*(r[0] for r in intervals.values() if r[0]<len(text))})
    mode,why="auto",""
    for x,y in zip(starts, starts[1:]+[len(text)]):
        if x in cuts:mode,why=cuts[x]
        mark,detail=intervals.get(x,(y,"",""))[1:]
        r = {"user":"U","host":"H"}.get(mode,role)
        must(not mark or mode not in ("skip","hold"),"已隔离范围内禁止插入保留标记")
        must(mark not in ("gift","aside") or r=="H","谢礼与插播只能属于主播")
        must(mark!="gift" or mode!="solo","独白不可标作当前网友赠礼后的回应")
        s = text[x:y]
        for pos,a,b in sorted(fixes, reverse=True):
            if x<=pos<y:
                must(text[pos:pos+len(a)]==a and pos+len(a)<=y,"修改与切分冲突")
                p=pos-x
                s=s[:p]+b+s[p+len(a):]
        s = s.strip()
        natural=mark in ("gift","keep") or (mark=="aside" and detail=="gift")
        drop = [v for v in old if not(natural and v=="long_repetition")]
        if mode in ("skip","hold"):
            drop.append(mode+"_"+why)
        if split=="quarantine":
            drop.append("incomplete_directory")
        if r=="P":
            s=LINK.sub("",s).strip()
            norm=re.sub(r"\s+","",s)
            if norm in seen_posts:
                drop.append("duplicate_blog")
            if not drop:
                seen_posts.add(norm)
            if s in ("分享图片","转发微博"):
                drop.append("no_authored_text")
        if not any(c.isalnum() for c in s) or re.fullmatch(r"[xX…。，？！、\s]+",s):
            drop.append("no_content")
        if re.search(r"API调用失败|Client Error:|请不吝点赞|明镜与点点栏目|<\||</?think>|�",s):
            drop.append("transcript_artifact")
        if not natural and re.search(r"(.)\1{19,}|(.{2,6})\2{14,}",s):
            drop.append("long_repetition")
        if re.search(r"(?<!\d)(?:1[3-9]\d{9}|[1-9]\d{16}[\dXx])(?!\d)|[\w.+-]+@[\w.-]+\.\w+",s):
            drop.append("possible_identifier")
        yield dict(source=key[0],line=key[1],part=key[2],start=x,end=y,role=ROLE[r],text=s,
                   split=split,action=mode,reason=why,exclude=sorted(set(drop)),
                   mark=mark,detail=detail,
                   reset_before=bool(drop or r=="P" or (x in cuts and (mode in ("cut","solo") or
                                     (mode=="user" and why=="switch")))),
                   solo=(mode=="solo"),mask_x=bool(re.search("[xX]{2,}",s)))
