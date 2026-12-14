import json
from pathlib import Path
import tempfile
import unittest

from receive import receive
from post_index import build, shortcode


class IntakeTest(unittest.TestCase):
    def test_shared_post(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            url = "https://www.instagram.com/reel/Test_A1/"
            receive(root, url + "?igsh=PRIVATE")
            self.assertIn("대기", receive(root, "https://instagram.com/p/Test_A1/"))
            note = root / "verified/posts/Test_A1.md"
            text = note.read_text(encoding="utf8")
            self.assertNotIn("PRIVATE", text)
            self.assertEqual(len(list(note.parent.glob("*.md"))), 1)
            text = text.replace("상태: 대기", "상태: 확인")
            note.write_text(text, encoding="utf8")
            self.assertRaises(ValueError, build, root)
            note.write_text(text.replace("공유 주소만 접수, 원본 미열람", "1/1")
                            .replace("미확인", "테스트").replace("적용: 대기", "적용: 표지 60%"),
                            encoding="utf8")
            self.assertRaises(ValueError, build, root)
            category = root / "icons"
            (category / "collections").mkdir(parents=True)
            row = dict(id="test", source_url=url, items=[dict(name="test")])
            data = category / "data.json"
            data.write_text(json.dumps(dict(collections=[row])))
            (category / "README.md").write_text("[test](collections/test.md)")
            doc = category / "collections/test.md"
            doc.write_text("Test_A1 [note](../../verified/posts/Test_A1.md)")
            self.assertIn("[확인]", build(root))
            data.write_text(json.dumps(dict(collections=[dict(row, items=[])])))
            self.assertRaises(ValueError, build, root)  # analysed posts must list items
            data.write_text(json.dumps(dict(collections=[row, row])))
            self.assertRaises(ValueError, build, root)
            data.write_text(json.dumps(dict(collections=[row])))
            doc.write_text("")
            self.assertRaises(ValueError, build, root)

    def test_url_forms(self):
        for url in ["https://www.instagram.com/p/Ab_1-/?igsh=x", "http://instagram.com/reel/Ab_1-",
                    "https://www.instagram.com/reels/Ab_1-/", "https://www.instagram.com/some.user/p/Ab_1-/",
                    "https://instagr.am/p/Ab_1-/", "https://m.instagram.com/tv/Ab_1-/?img_index=3"]:
            self.assertEqual(shortcode(url), "Ab_1-", url)
        for url in ["https://www.instagram.com/share/p/BAbc/", "https://example.com/p/Ab_1-/",
                    "https://www.instagram.com/stories/user/123/"]:
            self.assertRaises(ValueError, shortcode, url)

    def test_collector_save_is_unread(self):
        """A collection saved the usual way, with no evidence note, is listed for analysis."""
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "verified").mkdir()
            category = root / "posters"
            (category / "collections").mkdir(parents=True)
            rows = [dict(id="new", source="https://www.instagram.com/p/New_1/", items=[]),
                    dict(id="site", source_url="https://example.com/x", items=[])]
            (category / "data.json").write_text(json.dumps(dict(collections=rows)))
            (category / "README.md").write_text("[n](collections/new.md) [s](collections/site.md)")
            (category / "collections/new.md").write_text("# new")
            (category / "collections/site.md").write_text("# site")
            index = build(root)
            self.assertIn("미분석 · New_1", index)
            self.assertIn("주소 확인 필요 · site", index)
            self.assertIn("## 분석 대기 (2)", index)


if __name__ == "__main__":
    unittest.main()
