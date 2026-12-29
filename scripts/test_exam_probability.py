"""Independent checks for the probability chapter's bilingual worked examples."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import unittest

CHAPTER = (Path(__file__).resolve().parents[1] / "courses" /
           "statistics-and-probability" / "chapters" / "02-probability-and-bayes.lmd")


class ProbabilityExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lessons = {part.split('"')[1]: part.split("@@@ en\n", 1)
                       for part in CHAPTER.read_text(encoding="utf8").split("@@@ lesson\n")[1:]}

    def test_pairwise_independence(self):
        outcomes = list(product((0, 1), repeat=2))
        events = [{(a,b) for a,b in outcomes if condition(a,b)}
                  for condition in (lambda a,b: a, lambda a,b: b, lambda a,b: a == b)]
        for left, right in combinations(events, 2):
            self.assertEqual(len(left & right)*len(outcomes), len(left)*len(right))
        triple = F(len(set.intersection(*events)), len(outcomes))
        self.assertNotEqual(triple, F(1,2)**3)
        for text in self.lessons["independence"]:
            self.assertIn(str(triple) + r"\ne(1/2)^3", text)

    def test_repeated_alerts(self):
        # Condition on the first alert and update its odds for an independent retest.
        odds = F(1,99)
        likelihood_ratio = F(90,5)
        for _ in range(2):
            odds *= likelihood_ratio
            posterior = odds / (1 + odds)
            for text in self.lessons["bayes-rule"]:
                tex = r"\frac{%d}{%d}" % (posterior.numerator, posterior.denominator)
                self.assertIn(str(posterior), text.replace(tex, str(posterior)))
        self.assertEqual(posterior, F(324,324+99))
        for text in self.lessons["bayes-rule"]:
            self.assertIn("p>" + str(1 / (1 + likelihood_ratio)), text)
