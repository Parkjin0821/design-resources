import json
from pathlib import Path
import tempfile
import unittest

from receive import receive
from post_index import build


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
            data.write_text(json.dumps(dict(collections=[row, row])))
            self.assertRaises(ValueError, build, root)
            data.write_text(json.dumps(dict(collections=[row])))
            doc.write_text("")
            self.assertRaises(ValueError, build, root)


if __name__ == "__main__":
    unittest.main()
