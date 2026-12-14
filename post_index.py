"""Connect Instagram shortcodes to saved evidence. No network access."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit


def shortcode(url):
    parsed = urlsplit(url)
    match = re.fullmatch(r"/(?:p|reel|tv)/([A-Za-z0-9_-]+)/?", parsed.path)
    if parsed.scheme != "https" or parsed.hostname not in {"instagram.com", "www.instagram.com", "m.instagram.com"} or not match:
        raise ValueError(f"Check Instagram URL: {url}")
    return match[1]


def build(root):
    def read(p):
        return p.read_text(encoding="utf-8")

    notes = {}
    for path in sorted((root / "verified").glob("0[12356]-*.md")):
        for key in re.findall(r'<a id="ig-([\w-]+)"></a>', read(path)):
            block = read(path).split(f'<a id="ig-{key}"></a>', 1)[1].split('<a id="ig-', 1)[0]
            if key in notes or not re.search(r'/(?:p|reel|tv)/'+re.escape(key)+r'(?=/|\s|\)|$)', block):
                raise ValueError(f"Check evidence: {key}")
            notes[key] = ("기존 기록", f"{path.name}#ig-{key}")

    for path in (root / "verified/posts").glob("*.md"):
        fields = dict(re.findall(r"^- ([^:\n]+):[ \t]*(.*)$", read(path), re.M))
        key = shortcode(fields.get("URL", ""))
        status = fields.get("상태")
        if key in notes or path.stem != key or status not in {"대기", "확인"}:
            raise ValueError(f"Check ID/status: {path}")
        for name in ["확인일", "확인 범위"] + (["캡션", "링크", "관찰", "적용"] if status == "확인" else []):
            value = fields.get(name, "").strip()
            if not value or (status == "확인" and name != "링크" and value in {"미확인", "대기", "접근 실패"}):
                raise ValueError(f"{path}: {name}")
        notes[key] = (status, f"posts/{path.name}")

    docs = {}
    for path in root.glob("*/data.json"):
        for row in json.loads(read(path))["collections"]:
            key = shortcode(row.get("source_url") or row.get("source") or "")
            doc = path.parent / "collections" / (row["id"] + ".md")
            if key in docs or key not in notes or key not in read(doc) or not row["items"]:
                raise ValueError(f"Duplicate, empty or missing evidence/source: {doc} ({key})")
            if f"(../../verified/{notes[key][1]})" not in read(doc):
                raise ValueError(f"Missing evidence link: {doc}")
            if f"(collections/{doc.name})" not in read(path.parent / "README.md"):
                raise ValueError(f"Missing README entry: {doc}")
            docs[key] = doc.relative_to(root).as_posix()

    lines = ["# 게시물별 확인 기록", "", "대기는 제작 근거에서 제외한다. 기존 기록은 수집 당시의 확인 내용이다.",
             "", "| 게시물 ID | 분야 및 상세 | 확인 근거 |", "|---|---|---|"]
    for key, (status, link) in sorted(notes.items()):
        if key not in docs and status != "대기":
            raise ValueError(f"Missing collection: {key}")
        doc = docs.get(key)
        item = f"[{doc.split('/')[0]}](../{doc})" if doc else "분류 전"
        lines.append(f"| {key} | {item} | [{status}]({link}) |")
    return "\n".join(lines) + "\n"
