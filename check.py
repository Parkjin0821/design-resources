"""Check local reference integrity. Use --update to refresh counts."""
import argparse
import sys
sys.dont_write_bytecode = True
from post_index import build
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--update", action="store_true")
args = parser.parse_args()


def read(path):
    return (root / path).read_text(encoding="utf-8")


def require(ok, message):
    if not ok:
        raise SystemExit(message)


manifest = json.loads(read("manifest.json"))
require(manifest["read_order"] == ["AGENTS.md"], "Check entry point")
require(read("CLAUDE.md").strip() == "@AGENTS.md", "Check Claude import")
categories = {}
for path in sorted(root.glob("*/data.json")):
    folder = path.parent
    rows = json.loads(read(path))["collections"]
    ids = [row["id"] for row in rows]
    require(len(set(ids)) == len(ids), f"Duplicate ID in {path}")
    require(f"({folder.name}/README.md)" in read("README.md"), folder.name)
    for key in ids:
        doc = folder / "collections" / f"{key}.md"
        require(doc.is_file(), f"Missing {doc}")
    categories[folder.name] = dict(collections=len(rows),
                                   items=sum(len(row["items"]) for row in rows))

workflows = sorted(root.glob("workflows/*.md"))
require(len(workflows) >= 5, "Missing workflows")
for doc in workflows:
    require(f"(workflows/{doc.name})" in read("AGENTS.md"), doc.name)
index = build(root)
if args.update:
    (root / "verified/posts.md").write_text(index, encoding="utf-8")
else:
    require(index == read("verified/posts.md"), "Run python check.py --update")
for doc in [*root.glob("*.md"), *workflows, root / "verified/README.md",
            *root.glob("*/README.md")]:
    for link in re.findall(r"\]\(([^)]+)\)", read(doc)):
        if "<" not in link and ":" not in link and not link.startswith("#"):
            require((doc.parent / link.split("#")[0]).exists(), f"{doc} -> {link}")

fonts = re.findall(r"^\| ([^|]+) \| ", read("fonts/USABLE.md"), re.M)[1:]
require(len(set(fonts)) == len(fonts) > 0, "Check usable font rows")
expected = dict(manifest, categories=categories,
                total_collections=sum(c["collections"] for c in categories.values()),
                total_items=sum(c["items"] for c in categories.values()),
                usable_fonts=len(fonts))
if args.update:
    (root / "manifest.json").write_text(
        json.dumps(expected, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
else:
    require(expected == manifest, "Counts changed. Review and run python check.py --update")
print(f"OK: {len(categories)} categories, {expected['total_collections']} collections, "
      f"{expected['total_items']} items, {len(fonts)} fonts, {len(workflows)} workflows")
