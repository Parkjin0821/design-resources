"""Accept one public Instagram or Threads link. Never fetch or classify unseen media."""
import argparse
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from post_index import canonical, records, shortcode


def receive(root, url):
    key = shortcode(url)
    if key in records(root)[0]:
        return f"이미 저장됨 · {key}"
    folder = root / "inbox"
    folder.mkdir(exist_ok=True)
    path = folder / f"{key}.json"
    with path.open("x", encoding="utf-8", newline="\n") as out:
        out.write(json.dumps({"url": canonical(url)}, ensure_ascii=False) + "\n")
    return f"대기 · inbox/{key}.json"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    print(receive(Path(__file__).resolve().parent, parser.parse_args().url))
    print("로컬 상태. 저장소 반영 후 Actions가 색인과 집계를 갱신한다.")
