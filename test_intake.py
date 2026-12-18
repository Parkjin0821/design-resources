import json
from pathlib import Path
import tempfile
import unittest

from receive import receive
from post_index import build, canonical, shortcode


class IntakeTest(unittest.TestCase):
    def test_shared_post(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            url = "https://www.instagram.com/reel/Test_A1/"
            receive(root, url + "?igsh=PRIVATE")
            self.assertIn("이미 저장됨", receive(root, "https://instagram.com/p/Test_A1/"))
            note = root / "inbox/Test_A1.json"
            self.assertEqual(json.loads(note.read_text(encoding="utf8")), {"url": url})
            self.assertIn("미분석 · [Test_A1]", build(root))
            category = root / "icons"
            (category / "collections").mkdir(parents=True)
            row = dict(id="test", source_url=url, items=[dict(name="test")])
            data = category / "data.json"
            data.write_text(json.dumps(dict(collections=[row])))
            (category / "README.md").write_text("[test](collections/test.md)")
            doc = category / "collections/test.md"
            doc.write_text("Test_A1 [note](../../verified/posts/Test_A1.md)")
            self.assertRaises(ValueError, build, root)  # duplicate across inbox and collections
            note.unlink()
            self.assertIn("미분석", build(root))
            data.write_text(json.dumps(dict(collections=[row, row])))
            self.assertRaises(ValueError, build, root)
            data.write_text(json.dumps(dict(collections=[])))
            self.assertRaises(ValueError, build, root)  # orphan collection
            data.write_text(json.dumps(dict(collections=[row])))
            notes = root / "verified/posts"
            notes.mkdir(parents=True)
            legacy = notes / "Test_A1.md"
            legacy.write_text(f"- URL: {url}\n- 상태: 대기\n- 확인일: 2026-12-14\n- 확인 범위: 미열람", encoding="utf8")
            self.assertIn("대기", build(root))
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

    def test_threads_forms(self):
        standard = "https://www.threads.com/@some.user/post/Ab_1-"
        for url in [standard, standard + "/", standard + "?xmt=x", "http://threads.com/@some.user/post/Ab_1-",
                    "https://www.threads.net/@some.user/post/Ab_1-/"]:
            self.assertEqual(shortcode(url), "Ab_1-", url)
            self.assertEqual(canonical(url), standard, url)
        for url in ["https://www.threads.com/@some.user", "https://www.threads.com/post/Ab_1-",
                    "https://www.threads.com/@some.user/post/Ab_1-/media"]:
            self.assertRaises(ValueError, shortcode, url)
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            receive(root, standard + "?xmt=secret")
            note = root / "inbox/Ab_1-.json"
            self.assertEqual(json.loads(note.read_text(encoding="utf8")), {"url": standard})
            self.assertIn("이미 저장됨", receive(root, "https://threads.net/@some.user/post/Ab_1-"))
            self.assertIn("미분석 · [Ab_1-]", build(root))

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
            self.assertIn("미분석 · [New_1]", index)
            self.assertIn("주소 확인 필요 · site", index)
            self.assertIn("## 분석 대기 (2)", index)


if __name__ == "__main__":
    unittest.main()
