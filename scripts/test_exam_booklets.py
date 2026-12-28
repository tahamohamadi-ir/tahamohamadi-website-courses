"""Regression checks for printed exams and the synthetic SPSS datasets."""
import re
import unittest
from statistics import mean, variance
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "courses"


def datasets(name):
    path = ROOT / "statistics-and-probability" / "labs" / "software" / name
    blocks = re.findall(r"BEGIN DATA\s+(.*?)\s+END DATA\.", path.read_text(encoding="utf8"), re.S)
    return [[list(map(float, row.split())) for row in block.splitlines()] for block in blocks]


class AssessmentChecks(unittest.TestCase):
    def test_booklets(self):
        folder = ROOT / "elementary-linear-algebra" / "assessments"
        ids = []
        for lang in ("fa", "en"):
            for kind in ("QUESTIONS", "ANSWERS"):
                text = (folder / f"{kind}.{lang}.md").read_text(encoding="utf8")
                *papers, review = text.split("\n## ")
                self.assertEqual(len(papers), 3)
                for paper in papers:
                    self.assertEqual(re.findall(r"^(\d+)\. ", paper, re.M), list("12345"))
                ids.append(re.findall(r"^### .*", review, re.M))
                self.assertEqual(len(set(ids[-1])), 73)
                self.assertEqual(ids[-1], ids[0])

    def test_spss_core(self):
        scores, signs, pairs, table, groups, train, test = datasets("core_lab.sps")
        self.assertEqual(mean(scores[0]), 13.5)
        sample = [12 + s * 15**0.5 for s in signs[0]]
        self.assertAlmostEqual((mean(sample)-10)/(variance(sample)/len(sample))**0.5, 2)
        self.assertEqual(mean(b-a for a,b in pairs), 3.5)
        cells = {(i,j): n for i,j,n in table}
        chi = 0
        for (i,j), n in cells.items():
            row = sum(v for (a,b),v in cells.items() if a == i)
            col = sum(v for (a,b),v in cells.items() if b == j)
            expected = row * col / sum(cells.values())
            chi += (n-expected)**2 / expected
        self.assertAlmostEqual(chi, 50/3)
        samples = [[y for g,y in groups if g == k] for k in (1,2,3)]
        self.assertEqual(3*variance(map(mean, samples))/mean(map(variance, samples)), 12)
        self.assertEqual(sum(x*(y-1-2*x) for x,y in train), 0)
        self.assertEqual(sum(y-1-2*x for x,y in train), 0)
        self.assertEqual(mean((y-1-2*x)**2 for x,y in test), 1)

    def test_spss_t(self):
        data, pairs = datasets("t_output_lab.sps")
        a,b = [[y for g,y in data if g == k] for k in (1,2)]
        va,vb = variance(a)/len(a), variance(b)/len(b)
        self.assertAlmostEqual((mean(a)-mean(b))/(va+vb)**0.5, -6/6.5**0.5)
        diff = [x-y for x,y in pairs]
        self.assertAlmostEqual(mean(diff)/(variance(diff)/len(diff))**0.5, 3*2**0.5)
