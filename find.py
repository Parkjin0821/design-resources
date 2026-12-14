"""Look up candidates in published metadata without fetching or claiming visual review."""
import argparse
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from evidence import load
from post_index import records


def normalize(s):
    return "".join(s.casefold().split())


def search(rows, terms, pending=False):
    for key, row in sorted(rows.items(), key=lambda pair: (not pair[1]["pending"], pair[0])):
        if pending and not row["pending"]:
            continue
        text = normalize(key + " " + json.dumps(row, ensure_ascii=False))
        if all(normalize(term) in text for term in terms):
            yield key, row


def catalog(root, snapshot):
    rows, errors = snapshot
    taxonomy = load(root / "catalog/taxonomy.json")
    lines = ["# 분야별 디자인 자료", "",
             "[검색 방법](../README.md) · [분석 대기](../verified/posts.md) · [분류 원본](taxonomy.json)", "",
             "첫 분류가 주 분야다. 다른 분류는 함께 검색할 활용 후보이며 제작 근거는 원본에서 확인한다.",
             "한 게시물이 여러 분야에 표시된다. 괄호 안은 각 분야에서 찾을 수 있는 게시물 수다.", "",
             f"게시물 {len(rows)}건 · 대분류 {len(taxonomy)}개 · 세부 분류 {sum(map(len, taxonomy.values()))}개",
             "", " | ".join(f"[{group}](#c{i})" for i, group in enumerate(taxonomy, 1))]
    for i, (group, subs) in enumerate([*taxonomy.items(), ("분류 전", [])], 1):
        entries = []
        for key, row in sorted(rows.items()):
            labels = row["labels"]
            if not (any(tag.startswith(group + "/") for tag in labels) or
                    (not labels and not subs)):
                continue
            title = " ".join(row["title"].split()).replace("|", "·").replace("[", "［").replace("]", "］")
            link = row.get("review") or row["link"]
            url = "../verified/" + link if link else "../" + row["doc"]
            entries.append(f"| [{title}]({url}) | {' · '.join(labels)} | [{key}]({row['url']}) |")
        lines.extend(["", f'<a id="c{i}"></a>', "", f"## {group} ({len(entries)})", "",
                      " · ".join(subs), ""])
        if entries:
            lines.extend(["| 기록 | 분류와 태그 | 원본 |", "|---|---|---|", *entries])
        else:
            lines.append("아직 등록된 자료가 없다.")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("terms", nargs="*", help="공백으로 구분한 검색어를 모두 포함")
    parser.add_argument("--pending", action="store_true")
    args = parser.parse_args()
    data, errors = records(Path(__file__).resolve().parent)
    hits = list(search(data, args.terms, args.pending))
    for key, row in hits:
        print(key, row["title"], "·", row["status"], "·", " ".join(row["labels"]) or row["folder"])
        print(" ", row["url"], row["doc"] or "", row.get("review") or row["link"] or "")
        if row.get("analysis", {}).get("remaining"):
            print("  남은 일", row["analysis"]["remaining"])
    for key, doc, status in errors:
        print(status, key, doc)
    print(f"게시물 {len(hits)}건 · 주소 확인 필요 {len(errors)}건")
