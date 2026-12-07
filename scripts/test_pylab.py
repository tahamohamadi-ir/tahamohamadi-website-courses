"""The `pylab` fence checks."""
import tempfile
import unittest
from pathlib import Path

from check_pylab import check_file
from lmdkit import pylab_error

GOOD = {"id": "a", "title": "t", "code": "print(1)", "output": "1"}


class PylabFieldTests(unittest.TestCase):
    def test_valid(self):
        self.assertIsNone(pylab_error(GOOD))

    def test_invalid(self):
        for change in (
            {"id": ""}, {"title": None}, {"code": " "}, {"output": 1},
            {"code": "x" * 4001}, {"timeout": 0}, {"timeout": True},
        ):
            with self.subTest(change=change):
                self.assertIsNotNone(pylab_error({**GOOD, **change}))
        self.assertIsNotNone(pylab_error(["a"]))


class PylabRunTests(unittest.TestCase):
    def check(self, code, output, timeout=5):
        body = (
            f"## s\n\n```pylab\nid: a\ntitle: t\ntimeout: {timeout}\n"
            f"code: |\n  {code}\noutput: |\n  {output}\n```\n\n"
            "```pylab\nid: a\ntitle: english half\n```\n"
        )
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "c.lmd"
            path.write_text(body, encoding="utf-8")
            return check_file(path)

    def test_matching_output(self):
        self.assertEqual(self.check("print('سلام', 2)", "سلام 2"), (1, []))

    def test_wrong_output_error_and_timeout(self):
        for code, output, timeout, word in (
            ("print(2)", "3", 5, "printed"),
            ("raise ValueError('no')", "x", 5, "failed"),
            ("while True: pass", "x", 1, "timed out"),
        ):
            with self.subTest(word=word):
                errors = self.check(code, output, timeout)[1]
                self.assertEqual(len(errors), 1)
                self.assertIn(word, errors[0])


if __name__ == "__main__":
    unittest.main()
