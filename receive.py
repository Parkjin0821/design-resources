"""Register a shared Instagram URL without claiming the post was viewed."""
import argparse
from datetime import datetime, timedelta, timezone
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlsplit

sys.dont_write_bytecode = True
from post_index import build, shortcode


def receive(root, url):
    key = shortcode(url)
    existing = next((line for line in build(root).splitlines()
                     if line.startswith(f"| {key} |")), None)
    if existing:
        return existing
    folder = root / "verified/posts"
    folder.mkdir(parents=True, exist_ok=True)
    note = folder / f"{key}.md"
    date = datetime.now(timezone(timedelta(hours=9))).date()
    path = urlsplit(url).path.rstrip("/")
    with note.open("x", encoding="utf-8", newline="\n") as out:
        out.write(f"""# {key}
- URL: https://www.instagram.com{path}/
- 상태: 대기
- 확인일: {date}
- 확인 범위: 공유 주소만 접수, 원본 미열람
- 캡션: 미확인
- 링크: 미확인
- 관찰: 미확인
- 수치: 미확인
- 적용: 대기
- 맞는 작업: 대기
- 규칙 대조: 대기
- 피할 것: 대기
""")
    return f"대기 기록 생성: {note.name}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    root = Path(__file__).resolve().parent
    print(receive(root, parser.parse_args().url))
    subprocess.run([sys.executable, str(root / "check.py"), "--update"], check=True)
    print("로컬 검사 완료. GitHub 반영은 별도 확인 필요.")
