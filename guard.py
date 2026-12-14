"""Compare the proposed snapshot with the base commit, before regenerating indexes."""
import json
from pathlib import Path
import re
import subprocess
import sys

from evidence import require
from post_index import shortcode

GENERATED = {"catalog/README.md", "manifest.json", "verified/posts.md"}


def check_changes(changes, before, after):
    """Protect earlier entries even if a writer has regenerated all totals."""
    additions = {p for p, status in changes.items() if status == "A"}
    receipts = {p for p in additions if p.startswith("inbox/") and p.endswith(".json")}
    legacy = {p for p in additions if re.fullmatch(r"[^/]+/collections/[^/]+\.md", p)}
    edited = changes.keys() - GENERATED
    if receipts:
        require(edited == receipts, "수집함 접수와 다른 변경은 분리하세요")
    if legacy:
        allowed = set(legacy)
        for p in legacy:
            folder = p.split("/")[0]
            allowed.update({f"{folder}/data.json", f"{folder}/README.md"})
        require(edited == allowed, "기존 방식 수집은 분야별 3개 파일만 허용")
    for path, status in changes.items():
        if path.startswith("inbox/"):
            require(path == "inbox/README.md" or
                    (status == "A" and re.fullmatch(r"inbox/[\w-]+\.json", path)),
                    f"접수 기록은 추가만 허용: {path}")
        if "/images/" in path and status != "D":
            raise ValueError(f"공개 저장소 이미지 추가·교체 금지: {path}")
        if status == "D" and ("/collections/" in path or path.startswith("verified/")
                              or path.endswith("/data.json")):
            raise ValueError(f"기록 삭제 감지: {path}")
        if status != "M":
            continue
        if path.endswith("/data.json"):
            old, new = [json.loads(reader(path))["collections"] for reader in (before, after)]
            ids = {row["id"]: row for row in new}
            for row in old:
                key = row["id"]
                require(key in ids, f"컬렉션 삭제: {key}")
                require(ids[key].get("source_url") == row.get("source_url"), f"출처 변경: {key}")
                if legacy:
                    require(ids[key] == row, f"수집 중 기존 자료 변경: {key}")
            if legacy:
                require(new[:len(old)] == old, "기존 순서 변경")
                for row in new[len(old):]:
                    shortcode(row["source_url"])
                    require(f"{path.split('/')[0]}/collections/{row['id']}.md" in legacy,
                            "기존 파일을 새 항목으로 등록할 수 없음")
        if legacy and path.endswith("/README.md"):
            new = iter(after(path).splitlines())
            require(all(line in new for line in before(path).splitlines() if line.strip()),
                    f"기존 목록 훼손: {path}")


def compare(base):
    require(re.fullmatch("[0-9a-f]{40}", base), "기준 커밋 SHA 필요")
    if base == "0" * 40:
        return

    def git(*args):
        return subprocess.check_output(["git", *args]).decode("utf-8").replace("\r\n", "\n")

    parts = git("diff", "--no-renames", "--name-status", "-z", base, "HEAD").split("\0")
    changes = dict(zip(parts[1::2], parts[::2]))
    check_changes(changes, lambda p: git("show", f"{base}:{p}"),
                  lambda p: Path(p).read_text(encoding="utf-8"))
    print(f"Checked {len(changes)} changed paths against {base[:7]}")


if __name__ == "__main__":
    compare(sys.argv[1])
