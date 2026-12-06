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
        self.assertEqual(build(DRAFT).count("@@@ lesson\n"), 8)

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
