"""Connect Instagram shortcodes to saved evidence. No network access."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

HOSTS = {"instagram.com", "www.instagram.com", "m.instagram.com", "instagr.am", "www.instagr.am"}
# /p/ID, /reel/ID, /reels/ID, /tv/ID, and the same after a user name (/name/p/ID).
POST_PATH = re.compile(r"/(?:[A-Za-z0-9._]+/)?(?:p|reels?|tv)/([A-Za-z0-9_-]+)/?")


def shortcode(url):
    parsed = urlsplit(url.strip())
    if parsed.scheme not in {"https", "http"} or parsed.hostname not in HOSTS:
        raise ValueError(f"Check Instagram URL: {url}")
    if parsed.path.startswith("/share/"):
        # Share links carry a different code than the post. Resolving them needs the network.
        raise ValueError(f"Share link: open it once and use the post address it lands on: {url}")
    match = POST_PATH.fullmatch(parsed.path)
    if not match:
        raise ValueError(f"Check Instagram URL: {url}")
    return match[1]


def build(root):
    def read(p):
        return p.read_text(encoding="utf-8")

    notes = {}
    for path in sorted((root / "verified").glob("0[12356]-*.md")):
        text = read(path)
        for key in re.findall(r'<a id="ig-([\w-]+)"></a>', text):
            block = text.split(f'<a id="ig-{key}"></a>', 1)[1].split('<a id="ig-', 1)[0]
            if key in notes or not re.search(r'/(?:p|reel|tv)/' + re.escape(key) + r'(?=/|\s|\)|$)', block):
                raise ValueError(f"Check evidence: {key}")
            notes[key] = ("기존 기록", f"{path.name}#ig-{key}")

    for path in (root / "verified/posts").glob("*.md"):
        fields = dict(re.findall(r"^- ([^:\n]+):[ \t]*(.*)$", read(path), re.M))
        key = shortcode(fields.get("URL", ""))
        status = fields.get("상태")
        if key in notes or path.stem != key or status not in {"대기", "확인"}:
            raise ValueError(f"Check ID/status: {path}")
        for name in ["확인일", "확인 범위"] + (["캡션", "링크", "관찰", "수치", "적용", "맞는 작업", "규칙 대조", "피할 것"] if status == "확인" else []):
            value = fields.get(name, "").strip()
            if not value or (status == "확인" and name != "링크" and value in {"미확인", "대기", "접근 실패"}):
                raise ValueError(f"{path}: {name}")
        notes[key] = (status, f"posts/{path.name}")

    # A collection saved without any evidence note (the collector's usual save) is "미분석":
    # it stays usable as a lead, never as a design basis, until Claude or Codex analyses it.
    docs, unread = {}, []
    for path in sorted(root.glob("*/data.json")):
        for row in json.loads(read(path))["collections"]:
            source = row.get("source_url") or row.get("source") or ""
            doc = path.parent / "collections" / (row["id"] + ".md")
            rel = doc.relative_to(root).as_posix()
            if f"(collections/{doc.name})" not in read(path.parent / "README.md"):
                raise ValueError(f"Missing README entry: {doc}")
            try:
                key = shortcode(source)
            except ValueError:
                unread.append((row["id"], rel, "주소 확인 필요"))
                continue
            if key in docs:
                raise ValueError(f"Duplicate post {key}: {docs[key]} and {rel}")
            docs[key] = rel
            if key not in notes:
                unread.append((key, rel, "미분석"))
            elif key not in read(doc) or f"(../../verified/{notes[key][1]})" not in read(doc):
                raise ValueError(f"Missing evidence link: {doc}")
            elif notes[key][0] != "대기" and not row["items"]:
                # Only analysed posts must list what they show; a bare saved address is fine.
                raise ValueError(f"Empty items on an analysed post: {doc}")

    rows = []
    for key, (status, link) in sorted(notes.items()):
        if key not in docs and status != "대기":
            raise ValueError(f"Missing collection: {key}")
        doc = docs.get(key)
        item = f"[{doc.split('/')[0]}](../{doc})" if doc else "분류 전"
        rows.append(f"| {key} | {item} | [{status}]({link}) |")
        if status == "대기":
            unread.append((key, doc, "대기"))
    for key, doc, status in unread:
        if status != "대기":
            rows.append(f"| {key} | [{doc.split('/')[0]}](../{doc}) | {status} |")

    lines = ["# 게시물별 확인 기록", "",
             "`python check.py --update`가 만드는 파일이다. 손으로 고치지 않는다.",
             "대기·미분석·주소 확인 필요는 제작 근거에서 제외한다. 기존 기록은 수집 당시의 확인 내용이다.", "",
             f"## 분석 대기 ({len(unread)})", ""]
    if unread:
        lines += [f"- {status} · {key} · " + (f"[{doc}](../{doc})" if doc else "분류 전")
                  for key, doc, status in sorted(unread, key=lambda u: (u[2], u[0]))]
    else:
        lines.append("없음")
    lines += ["", "## 전체", "", "| 게시물 ID | 분야 및 상세 | 확인 근거 |", "|---|---|---|"]
    lines += sorted(rows, key=str.lower)
    return "\n".join(lines) + "\n"
