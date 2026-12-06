"""Independent arithmetic and LMD structural regression checks for the statistics draft."""
import unittest
from pathlib import Path
from statistics import mean, median, multimode, variance, stdev
from lmdkit import check_course, build

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "curriculum" / "drafts" / "statistics-and-probability"

class StatisticsDraftTests(unittest.TestCase):
    def test_draft_structure(self):
        report = check_course(DRAFT)
        self.assertEqual(report.errors, [])
        self.assertEqual(build(DRAFT).count("@@@ lesson\n"), 14)

    def test_twenty_observations(self):
        x = [8,9,10,10,11,11,12,12,12,13,13,14,14,15,15,16,16,17,18,24]
        self.assertEqual(len(x), 20)
        self.assertEqual(sum(x), 270)
        self.assertEqual(mean(x), 13.5)
        self.assertEqual(median(x), 13)
        self.assertEqual(multimode(x), [12])
        self.assertEqual(median(x[:10]), 11)
        self.assertEqual(median(x[10:]), 15.5)
        self.assertAlmostEqual(variance(x), 255/19)
        self.assertAlmostEqual(stdev(x), (255/19)**0.5)
        self.assertEqual([sum(a <= v < b for v in x) for a,b in [(5,10),(10,15),(15,20),(20,25)]], [2,11,6,1])
        self.assertEqual(mean(x[:-1]+[34]), 14)
    def test_examples(self):
        self.assertEqual(mean([8,10,14,16]), 12)
        self.assertEqual(mean([6,9,15]), 10)
        self.assertEqual(mean([4,5,5,6,30]), 10)
        self.assertEqual(variance([1,3,5]), 4)
        self.assertAlmostEqual(variance([2,4,6,8]), 20/3)
        self.assertEqual(median([12,16])-median([2,4]), 11)

    def test_probability_examples(self):
        from fractions import Fraction as F
        from math import comb, perm
        from itertools import product
        outcomes = list(product(("S", "F"), repeat=2))
        self.assertEqual(F(sum("F" in x for x in outcomes), len(outcomes)), F(3,4))
        self.assertEqual(F(1,2)+F(2,5)-F(1,5), F(7,10))
        self.assertEqual(perm(5,2), 20)
        self.assertEqual(comb(5,2), 10)
        self.assertEqual(10**3, 1000)
        self.assertEqual(comb(6,2), 15)
        self.assertEqual(comb(7,3), 35)
        self.assertEqual(F(18,20), F(9,10))
        self.assertEqual(F(18,26), F(9,13))
        self.assertEqual(F(8,80), F(1,10))
        self.assertEqual(F(2,5)*F(1,4), F(1,10))
        self.assertNotEqual(F(1,5)*F(3,10), F(12,100))
        self.assertEqual(F(1,4)*F(2,5), F(1,10))
        self.assertEqual(F(7,10)*F(2,100)+F(3,10)*F(8,100), F(38,1000))
        self.assertEqual(F(1,4)*F(2,5)+F(3,4)*F(8,100), F(16,100))
        self.assertEqual(F(90,585), F(2,13))
        self.assertEqual(F(1,10)*F(8,10)+F(9,10)*F(2,10), F(26,100))
        a,b = F(2,10)*F(8,10), F(8,10)*F(2,10)
        self.assertEqual(a/(a+b), F(1,2))
