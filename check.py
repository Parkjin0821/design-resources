"""Check local reference integrity. Use --update to refresh counts."""
import argparse
import sys
sys.dont_write_bytecode = True
from post_index import build, records
from find import catalog
from evidence import load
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
    rows = load(path)["collections"]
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
snapshot = records(root)
rows, errors = snapshot
taxonomy = load(root / "catalog/taxonomy.json")
require(all(len(subs) == len(set(subs)) > 0 for subs in taxonomy.values()), "Check taxonomy")
outputs = {"verified/posts.md": build(root, snapshot), "catalog/README.md": catalog(root, snapshot)}
for doc in [*root.glob("*.md"), *workflows, root / "verified/README.md",
            *root.glob("*/README.md")]:
    if doc.name == "README.md" and doc.parent.name == "catalog":
        continue
    for link in re.findall(r"\]\(([^)]+)\)", read(doc)):
        if "<" not in link and ":" not in link and not link.startswith("#"):
            require((doc.parent / link.split("#")[0]).exists(), f"{doc} -> {link}")

fonts = re.findall(r"^\| ([^|]+) \| ", read("fonts/USABLE.md"), re.M)[1:]
require(len(set(fonts)) == len(fonts) > 0, "Check usable font rows")
expected = dict(manifest, categories=categories,
                catalog=dict(groups=len(taxonomy), subgroups=sum(map(len, taxonomy.values())),
                             posts=len(rows), pending=sum(row["pending"] for row in rows.values()) + len(errors),
                             unclassified=sum(not row["labels"] for row in rows.values()),
                             structured=sum("review" in row for row in rows.values()),
                             historical_only=sum(not row["pending"] and "review" not in row for row in rows.values())),
                total_collections=sum(c["collections"] for c in categories.values()),
                total_items=sum(c["items"] for c in categories.values()),
                usable_fonts=len(fonts))
outputs["manifest.json"] = json.dumps(expected, ensure_ascii=False, indent=2) + "\n"
for name, content in outputs.items():
    if args.update:
        (root / name).write_text(content, encoding="utf-8", newline="\n")
    else:
        require(content == read(name), f"{name}: run python check.py --update")
print("Catalog:", expected["catalog"])
print(f"OK: {len(categories)} categories, {expected['total_collections']} collections, "
      f"{expected['total_items']} items, {len(fonts)} fonts, {len(workflows)} workflows")
