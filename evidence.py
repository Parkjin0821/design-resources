"""Check the consistency of reported observations. No browser or model calls."""
import json
import re
from datetime import date
from urllib.parse import urlsplit


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"{path}: duplicate {key}")
            result[key] = value
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def detailed(value):
    if not isinstance(value, str):
        return False
    clean = re.sub(r"[\W_]+", "", value.casefold())
    return len(clean) >= 6 and not re.fullmatch(
        r"(?:테스트|test|todo|미확인|대기|없음|접근실패|미재생|미열람|예시|\d)+", clean)


def fields(obj, names):
    for name in names.split():
        require(detailed(obj.get(name)), f"구체적인 기록 필요: {name}")


def valid_labels(labels, taxonomy):
    require(isinstance(labels, list) and labels and len(labels) == len(set(labels)),
            "분류 누락 또는 중복")
    for i, value in enumerate(labels):
        if i and re.fullmatch(r"#[\w·-]+", value):
            continue
        group, _, sub = value.partition("/")
        require(sub in taxonomy.get(group, []), f"분류표에 없는 값: {value}")


def review(data, taxonomy):
    """Return a derived scope. Never accept a self-declared successful state."""
    required = {"date", "title", "labels", "total", "videos", "slides", "caption", "links",
                "analysis", "remaining"}
    require(set(data) == required, f"확인 양식 필드 확인: {set(data) ^ required}")
    date.fromisoformat(data["date"])
    valid_labels(data["labels"], taxonomy)
    require(isinstance(data["title"], str) and data["title"].strip(), "제목 누락")
    total, videos, slides = (data[k] for k in ("total", "videos", "slides"))
    require(type(total) is int and total > 0, "전체 장수 필요")
    require(type(videos) is int and 0 <= videos <= total, "영상 개수 확인")
    require(isinstance(slides, list) and len(slides) <= total, "장수 초과")
    seen, observations = set(), set()
    clips = played = 0
    for slide in slides:
        n = slide["n"]
        require(type(n) is int and 1 <= n <= total and n not in seen, f"장 번호 오류: {n}")
        seen.add(n)
        kind = slide["type"]
        require(kind in ("image", "video"), "image 또는 video 필요")
        fields(slide, "observed")
        observation = re.sub(r"\s+", "", slide["observed"])
        require(observation not in observations, f"{n}장 관찰 내용 반복")
        observations.add(observation)
        if kind == "image":
            require(set(slide) == {"n", "type", "observed"}, "이미지 양식 확인")
            continue
        clips += 1
        duration, end = slide["duration_ms"], slide["watched_ms"]
        require(type(duration) is int and type(end) is int and 0 <= end <= duration,
                "영상 길이와 처음부터 연속 재생한 시간 확인")
        if duration and duration == end:
            fields(slide, "change")
            require(not re.search("미재생|재생 실패|정지 화면만", slide["change"]), "재생 범위 충돌")
            played += 1
    require(clips <= videos and len(seen) - clips <= total - videos, "사진·영상 합계 충돌")
    links = data["links"]
    require(isinstance(links, list), "외부 링크 목록 필요")
    urls = set()
    for link in links:
        url = link["url"]
        parsed = urlsplit(url)
        require(parsed.scheme in ("http", "https") and parsed.hostname and not parsed.username
                and url not in urls, f"외부 주소 확인: {url}")
        urls.add(url)
        require(link["mode"] in ("blocked", "text", "visual", "preview", "interactive"),
                "외부 링크 확인 방식 누락")
        fields(link, "result")
        if link["mode"] == "interactive":
            fields(link, "action before after")
    analysis = data["analysis"]
    require(isinstance(analysis, dict), "분석 형식 확인")
    remaining = data["remaining"]
    require(isinstance(remaining, str), "미완료 사유 확인")
    if remaining.strip():
        require(detailed(remaining), "남은 일 구체화")
        status = "부분 확인"
    else:
        require(len(seen) == total and played == videos, "일부 열람 또는 미재생. remaining에 사유 기입")
        fields(data, "caption")
        fields(analysis, "intent layout type color metrics strength weakness apply avoid fit compare")
        require(re.search(r"(측정|눈대중|추정).*\d|\d.*(측정|눈대중|추정)", analysis["metrics"]),
                "수치와 측정·추정 구분 필요")
        status = "원본 기록 완료"
    return f"{status} · {len(seen)}/{total}장 · 영상 {played}/{videos}"
