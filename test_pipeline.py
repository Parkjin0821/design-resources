import json
import tempfile
import unittest
from pathlib import Path

from evidence import review
from find import search
from guard import check_changes
from post_index import build, records
from receive import receive


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.tax = {"웹인터랙션": ["스크롤"], "웹디자인": ["브랜드"]}
        self.data = dict(
            title="연습용 두 장", date="2026-12-14", labels=["웹디자인/브랜드", "웹인터랙션/스크롤"],
            total=2, videos=1, caption="브랜드 페이지에서 제품을 탐색하는 흐름",
            slides=[dict(n=1, type="image", observed="왼쪽 두 줄 제목과 제품의 윤곽이 겹친다"),
                    dict(n=2, type="video", duration_ms=1500, watched_ms=1500,
                         observed="제품이 오른쪽에서 가운데로 이동한다", change="스크롤을 내리면 왼쪽에서 이름이 나타난다")],
            links=[dict(url="https://example.org", mode="preview", result="데모 영상만 재생 가능")],
            remaining="", analysis=dict(intent="두 제품을 비교하도록 유도한다", layout="중앙의 축을 기준으로 나눈다",
                type="폭이 좁은 제목을 두 줄로 배열했다", color="배경과 제품에 밝기 차이를 줬다",
                metrics="눈대중 제목 폭 약 60%", strength="큰 윤곽으로 제품을 구분한다",
                weakness="오른쪽 작은 문장은 대비가 약하다", apply="작은 문장을 하단에 분리한다",
                avoid="작은 글자를 사진에 겹치지 않는다", fit="제품 소개 페이지에 적절하다",
                compare="좁은 화면의 읽기 순서를 우선한다"))

    def test_complete(self):
        self.assertIn("원본 기록 완료", review(self.data, self.tax))

    def test_partial_not_complete(self):
        self.data["slides"].pop()
        with self.assertRaises(ValueError):
            review(self.data, self.tax)
        self.data["remaining"] = "두 번째 영상 확인 필요"
        self.assertIn("부분 확인", review(self.data, self.tax))

    def test_missing_playback(self):
        for end in (0, 1499, 1501, -1):
            self.data["slides"][1]["watched_ms"] = end
            with self.assertRaises(ValueError):
                review(self.data, self.tax)

    def test_fake_scope_or_bad_category(self):
        for change in (dict(total=9), dict(videos=0), dict(labels=["웹디자인/없는분야"]),
                       dict(caption="테스트"), dict(status="확인")):
            with self.assertRaises(ValueError):
                review(dict(self.data, **change), self.tax)
        self.data["slides"][1]["n"] = 1
        with self.assertRaises(ValueError):
            review(self.data, self.tax)

    def test_real_interaction_needs_observations(self):
        self.data["links"][0]["mode"] = "interactive"
        with self.assertRaises(ValueError):
            review(self.data, self.tax)

    def test_inbox_to_search(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "catalog").mkdir()
            for name, obj in [("taxonomy", self.tax), ("labels", {}), ("recheck", {})]:
                (root / f"catalog/{name}.json").write_text(json.dumps(obj))
            receive(root, "https://instagram.com/p/New_1?igsh=secret")
            self.assertIn("분석 대기 (1)", build(root))
            dest = root / "verified/reviews/New_1.json"
            dest.parent.mkdir(parents=True)
            dest.write_text(json.dumps(self.data))
            self.assertIn("분석 대기 (0)", build(root))
            rows, _ = records(root)
            self.assertEqual(len(list(search(rows, ["웹 디자인", "스크롤"]))), 1)
            self.assertEqual(len(list(search(rows, [], pending=True))), 0)
            self.data["remaining"] = "영상의 재생 구간 확인 필요"
            dest.write_text(json.dumps(self.data))
            self.assertIn("분석 대기 (1)", build(root))

    def test_wrong_or_private_receipt(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "inbox").mkdir()
            for url in ("https://www.instagram.com/p/Wrong/", "https://www.instagram.com/p/Test/?igsh=X"):
                (root / "inbox/Test.json").write_text(json.dumps(dict(url=url)))
                with self.assertRaises(ValueError):
                    build(root)


class GuardTests(unittest.TestCase):
    def test_receipt_only(self):
        check_changes({"inbox/Foo.json": "A"}, None, None)
        for path, status in [("AGENTS.md", "M"), ("verified/posts/Bar.md", "D"),
                             ("icons/images/test/01.svg", "A"), ("inbox/Bar.json", "M")]:
            with self.assertRaises(ValueError):
                check_changes({"inbox/Foo.json": "A", path: status}, None, None)

    def test_legacy_collector_cannot_overwrite(self):
        changes = {"icons/data.json": "M", "icons/README.md": "M", "icons/collections/new.md": "A"}
        old = dict(id="old", source_url="https://www.instagram.com/p/A/")
        new = dict(id="new", source_url="https://www.instagram.com/p/B/")
        def files(rows):
            return lambda p: json.dumps({"collections": rows}) if p.endswith("json") else "old"
        check_changes(changes, files([old]), files([old, new]))
        with self.assertRaises(ValueError):
            check_changes(changes, files([old]), files([new]))
        with self.assertRaises(ValueError):
            check_changes(dict(changes, **{"CLAUDE.md": "M"}), files([old]), files([old, new]))

    def test_no_new_public_images(self):
        with self.assertRaises(ValueError):
            check_changes({"icons/images/new/01.svg": "A"}, None, None)
