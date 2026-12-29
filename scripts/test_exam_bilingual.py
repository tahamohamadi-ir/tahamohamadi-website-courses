"""Guard against misplaced bilingual review cards and missing lesson sections."""
from pathlib import Path
import re
import unittest

import yaml


class BilingualReview(unittest.TestCase):
    def test_sections_and_cards(self):
        for course, expected in (("elementary-linear-algebra", 219), ("statistics-and-probability", 279)):
            seen = set()
            chapters = Path(__file__).resolve().parents[1] / "courses" / course / "chapters"
            for path in chapters.glob("*.lmd"):
                for lesson in path.read_text(encoding="utf8").split("@@@ lesson\n")[1:]:
                    fa, en = lesson.split("@@@ fa\n", 1)[1].split("@@@ en\n", 1)
                    self.assertEqual(fa.count("\n## "), en.count("\n## "), lesson[:80])
                    pairs = []
                    for body in (fa, en):
                        blocks = re.findall(r"```cards\n(.*?)\n```", body, re.S)
                        pairs.append([card for block in blocks for card in yaml.safe_load(block)])
                    for a, b in zip(*pairs, strict=True):
                        key = a["id"]
                        self.assertNotIn(key, seen)
                        seen.add(key)
                        self.assertEqual(key, b["id"])
                        self.assertNotRegex(b["q"], r"[آ-ی]{2}", key)
                        self.assertNotRegex(b.get("a", ""), r"[آ-ی]{2}", key)
                        if key.startswith("projection-onto-line-"):
                            self.assertRegex(a["q"], r"[آ-ی]{2}", key)
                            if key.endswith("c1"):
                                self.assertIn("coefficient", b["q"])
                                self.assertIn("$3$", b["a"])
                            if key.endswith("c3"):
                                self.assertIn("فاصله", a["q"])
                                self.assertIn("$27$", a["a"])
            self.assertEqual(len(seen), expected)

    def test_derivation_steps(self):
        for course, minimum in (("elementary-linear-algebra", 4), ("statistics-and-probability", 149)):
            chapters = Path(__file__).resolve().parents[1] / "courses" / course / "chapters"
            count = 0
            for path in chapters.glob("*.lmd"):
                for lesson in path.read_text(encoding="utf8").split("@@@ lesson\n")[1:]:
                    fa, en = lesson.split("@@@ en\n", 1)
                    def derivations(body):
                        blocks = re.findall(r"```derive\n(.*?)\n```", body, re.S)
                        return [yaml.safe_load(block) for block in blocks]
                    for left, right in zip(derivations(fa), derivations(en), strict=True):
                        self.assertEqual(left["id"], right["id"])
                        for step, translation in zip(left["steps"], right["steps"], strict=True):
                            self.assertEqual(step["tex"], translation["tex"], left["id"])
                            for part in (step, translation):
                                self.assertTrue(part["note"].strip(), left["id"])
                            count += 1
            self.assertGreaterEqual(count, minimum)
