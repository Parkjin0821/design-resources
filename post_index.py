"""Connect Instagram and Threads post IDs to saved evidence. No network access."""
import re
from evidence import load, require, review, valid_labels
from urllib.parse import urlsplit

HOSTS = {"instagram.com", "www.instagram.com", "m.instagram.com", "instagr.am", "www.instagr.am"}
# /p/ID, /reel/ID, /reels/ID, /tv/ID, and the same after a user name (/name/p/ID).
POST_PATH = re.compile(r"/(?:[A-Za-z0-9._]+/)?(?:p|reels?|tv)/([A-Za-z0-9_-]+)/?")
THREADS_HOSTS = {"threads.com", "www.threads.com", "threads.net", "www.threads.net"}
# /@name/post/ID. Threads addresses always carry the author, so it stays in the standard form.
THREADS_PATH = re.compile(r"/@([A-Za-z0-9._]+)/post/([A-Za-z0-9_-]+)/?")


def threads_post(url):
    parsed = urlsplit(url.strip())
    if parsed.scheme not in {"https", "http"} or parsed.hostname not in THREADS_HOSTS:
        return None
    match = THREADS_PATH.fullmatch(parsed.path)
    if not match:
        raise ValueError(f"Check Threads URL: {url}")
    return match[1], match[2]


def shortcode(url):
    threads = threads_post(url)
    if threads:
        return threads[1]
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


# These three narrative reports predate structured reviews. Keep them as historical notes.
HISTORY = {"DgIQT2MCIrD": (7, 0), "DgIzvLpkVAE": (9, 5), "DgWuqpxFR2F": (5, 0)}


def canonical(url):
    threads = threads_post(url)
    if threads:
        return f"https://www.threads.com/@{threads[0]}/post/{threads[1]}"
    key = shortcode(url)
    kind = urlsplit(url).path.rstrip("/").split("/")[-2]
    if kind == "reels":
        kind = "reel"
    return f"https://www.instagram.com/{kind}/{key}/"


def records(root):
    taxonomy = load(root / "catalog/taxonomy.json") if (root / "catalog").exists() else {}
    labels = load(root / "catalog/labels.json") if taxonomy else {}
    result = {}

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
        if status == "확인":
            require(key in HISTORY, f"{key}: 새 분석은 verified/reviews/<ID>.json 사용")
            count, videos = HISTORY[key]
            scope = fields["확인 범위"]
            require(scope.startswith(f"{count}/{count}장") and
                    (not videos or (f"영상 {videos}개" in scope and "끝까지 재생" in scope))
                    and not re.search("미재생|미열람|일부만", scope), f"{key}: 기존 기록 범위 충돌")
            status = "기존 개별 기록"
        notes[key] = (status, f"posts/{path.name}")

    # A collection saved without any evidence note (the collector's usual save) is "미분석":
    # it stays usable as a lead, never as a design basis, until the original has been reviewed.
    docs, unread = {}, []
    expected_docs = set()
    for path in sorted(root.glob("*/data.json")):
        for row in load(path)["collections"]:
            source = row.get("source_url") or row.get("source") or ""
            doc = path.parent / "collections" / (row["id"] + ".md")
            rel = doc.relative_to(root).as_posix()
            require(doc.is_file(), f"Missing {doc}")
            expected_docs.add(doc)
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
            result[key] = dict(doc=rel, url=canonical(source), title=row.get("title") or row["id"],
                               items=row["items"], folder=path.parent.name)
            if key not in notes:
                continue
            if key not in read(doc) or f"(../../verified/{notes[key][1]})" not in read(doc):
                raise ValueError(f"Missing evidence link: {doc}")
            elif notes[key][0] != "대기" and not row["items"]:
                # Only analysed posts must list what they show; a bare saved address is fine.
                raise ValueError(f"Empty items on an analysed post: {doc}")


    extra = set(root.glob("*/collections/*.md")) - expected_docs
    require(not extra, f"data.json에 없는 컬렉션: {extra}")
    for key, (status, link) in notes.items():
        if key not in docs:
            require(status == "대기", f"Missing collection: {key}")
            result[key] = dict(url=canonical(next(line[7:].strip() for line in
                read(root / "verified" / link).splitlines() if line.startswith("- URL: "))),
                title=key, doc=None, items=[], folder="분류 전")

    for path in sorted((root / "inbox").glob("*.json")):
        entry = load(path)
        key = shortcode(entry["url"])
        require(path.stem == key and key not in result, f"중복 또는 ID 불일치: {path}")
        require(set(entry) <= {"url", "labels"} and canonical(entry["url"]) == entry["url"],
                f"{path}: 공개 게시물 표준 주소와 선택적 분류만 허용")
        if "labels" in entry:
            valid_labels(entry["labels"], taxonomy)
        result[key] = dict(url=entry["url"], title=key, doc=path.relative_to(root).as_posix(),
                           items=[], folder="수집함", labels=entry.get("labels", []))

    require(not (labels.keys() - result.keys()), f"게시물 누락: {labels.keys() - result.keys()}")
    for key, row in result.items():
        status, link = notes.get(key, ("미분석", None))
        row.update(status=status, link=link, pending=status in {"대기", "미분석"})
        row.setdefault("labels", [])
        if key in labels:
            valid_labels(labels[key], taxonomy)
            row["labels"] = labels[key]

    reasons = load(root / "catalog/recheck.json") if taxonomy else {}
    for key, reason in reasons.items():
        require(key in notes, f"재검토 대상 누락: {key}")
        result[key].update(status=f"영상 재확인 · {reason}", pending=True)

    for path in sorted((root / "verified/reviews").glob("*.json")):
        key = path.stem
        require(key in result, f"미등록 게시물: {key}")
        data = load(path)
        try:
            status = review(data, taxonomy)
        except (ValueError, KeyError, TypeError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
        if key in HISTORY:
            require((data["total"], data["videos"]) == HISTORY[key], f"{key}: 기존 장수와 불일치")
        if key in reasons or "/reel/" in result[key]["url"]:
            require(data["videos"] > 0, f"{key}: 영상 수 누락")
        result[key].update(status=status, pending=bool(data["remaining"].strip()),
                           labels=data["labels"], title=data["title"],
                           review=f"reviews/{key}.json", analysis=data)
    return result, unread


def build(root, snapshot=None):
    result, unread = snapshot or records(root)
    unread = list(unread)
    rows = []
    for key, row in result.items():
        doc, status = row["doc"], row["status"]
        item = f"[{row['folder']}](../{doc})" if doc else "분류 전"
        if row["pending"]:
            unread.append((key, doc, status))
        if "review" in row:
            status = f"[{status}]({row['review']})"
        if row["link"]:
            if "review" in row:
                status += f" · [이전 기록]({row['link']})"
            else:
                status = f"[{status}]({row['link']})"
        rows.append(f"| {key} | {item} | {status} |")
    for key, doc, status in unread:
        if status == "주소 확인 필요":
            rows.append(f"| {key} | [{doc.split('/')[0]}](../{doc}) | {status} |")

    lines = ["# 게시물별 확인 기록", "",
             "[분류별 검색](../catalog/README.md) · [분석 방법](../INTAKE.md) · 자동 생성", "",
             "기존 기록은 간접 근거다. 원본 기록 완료도 외부 사이트 조작이나 자산 사용 허가를 보증하지 않는다.",
             "대기 건수는 신규·부분 확인·영상 재확인·주소 오류를 센다. 기존 자료는 선택할 때 다시 연다.", "",
             f"## 분석 대기 ({len(unread)})", ""]
    for key, doc, status in sorted(unread, key=lambda item: item[0]):
        target = result.get(key, {}).get("url")
        if key in result and result[key].get("review"):
            doc = "verified/" + result[key]["review"]
        text = f"[{key}]({target})" if target else key
        lines.append(f"- {status} · {text} · " + (f"[{doc}](../{doc})" if doc else "분류 전"))
    if not unread:
        lines.append("없음")
    lines += ["", "## 전체", "", "| 게시물 ID | 분야 및 상세 | 확인 근거 |", "|---|---|---|"]
    return "\n".join(lines + sorted(rows, key=str.lower)) + "\n"
