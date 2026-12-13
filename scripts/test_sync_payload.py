import unittest
from pathlib import Path

from sync_payload import payload


class PayloadTests(unittest.TestCase):
    def test_authored_courses(self):
        for path in Path("courses").glob("*/course.json"):
            body = payload(path.parent, "example")
            data = body["metadata"]
            self.assertEqual(body["bundle"], "example")
            self.assertEqual(data["slug"], path.parent.name)
            self.assertEqual(set(data["title"]), {"fa", "en"})
            self.assertNotIn("files", data)
            if data["slug"] == "english-language":
                self.assertIn("VFI", data["source"]["title"])
                self.assertIn("GFI", data["source"]["title"])
