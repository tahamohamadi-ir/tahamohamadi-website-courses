"""Recompute numeric quiz keys for three exam chapters from the exercise data."""
import math
import re
import unittest
from itertools import product
from pathlib import Path
from statistics import mean, pvariance

import yaml

COURSES = Path(__file__).resolve().parents[1] / "courses"
LA = "elementary-linear-algebra"
ST = "statistics-and-probability"


def quizzes(body):
    return [yaml.safe_load(block) for block in re.findall(r"```quiz\n(.*?)\n```", body, re.S)]


def resample_means(data):
    return [mean(draw) for draw in product(data, repeat=len(data))]


class ExamNumericKeys(unittest.TestCase):
    def check_keys(self, course, chapter, expected):
        path = COURSES / course / "chapters" / (chapter + ".lmd")
        seen = set()
        for lesson in path.read_text(encoding="utf-8").split("@@@ lesson\n")[1:]:
            fa, en = lesson.split("@@@ fa\n", 1)[1].split("@@@ en\n", 1)
            primary, translated = quizzes(fa), quizzes(en)
            self.assertEqual([q["id"] for q in primary], [q["id"] for q in translated])
            for q, translation in zip(primary, translated):
                if q["type"] != "numeric":
                    continue
                key = q["id"]
                self.assertNotIn(key, seen)
                seen.add(key)
                with self.subTest(quiz=key):
                    self.assertIn(key, expected)
                    # Translation-only blocks inherit the primary answer.
                    for data in (q, {**q, **translation}):
                        self.assertEqual(data["type"], "numeric")
                        self.assertAlmostEqual(data["answer"], expected[key], places=8)
        self.assertEqual(seen, set(expected))

    def test_spectral(self):
        # C - 4I has one pivot. The Hermitian examples have equal diagonals
        # and off-diagonal entries of modulus one.
        z1 = 2 / 2
        z2 = (3 - z1) / 2
        self.check_keys(LA, "09-supp-spectral", {
            "eigenvalues-eigenvectors-q1": max(3, 1),
            "eigenvalues-eigenvectors-multiplicity-q4": 3 - 1,
            "eigenvalues-eigenvectors-q3": 3 + 1,
            "eigenvalues-eigenvectors-q4": -4 / 2,
            "diagonalization-and-dynamics-q1": 3**2 - 1,
            "diagonalization-and-dynamics-q3": 3**3 - 1,
            "diagonalization-and-dynamics-q4": 100 * (0.6 + 0.4 * 0.5**3),
            "diagonalization-and-dynamics-independent-q1": 2**3,
            "hermitian-spectral-theorem-q1": 2 + abs(1j),
            "hermitian-spectral-theorem-q3": abs(1j)**2 + 1,
            "hermitian-spectral-theorem-q4": 100 * 8 / (8 + 2),
            "hermitian-spectral-theorem-independent-q1": 1 + abs(1j),
            "positive-definiteness-sylvester-q1": 3 * 2 - 1,
            "positive-definiteness-sylvester-q3": (2 + 2 * (-1))**2,
            "positive-definiteness-sylvester-q4": 5 - 4**2 / (4 * 4),
            "cholesky-factorization-q1": math.sqrt(5 - 1),
            "cholesky-factorization-q3": (2 * 2)**2,
            "cholesky-factorization-q4": (8 - 4 / 2) / 2,
            "cholesky-factorization-independent-q1": math.sqrt(10 - (2 / 2)**2),
            "mahalanobis-and-metric-learning-q1": 3**2 / 9 + 2**2,
            "mahalanobis-and-metric-learning-q3": 3**2 + 2**2,
            "mahalanobis-and-metric-learning-q4": z1**2 + z2**2,
            "mahalanobis-and-metric-learning-independent-q1": 2**2 / 4 + 1,
        })

    def test_estimation(self):
        draws = resample_means([2, 4])
        self.check_keys(ST, "05-estimation-and-confidence-intervals", {
            "st5-l01-q1": 6 / 40,
            "st5-l01-q3": mean([1, 3, 0, 4]),
            "st5-l02-q1": (-2)**2 + 3,
            "st5-l02-q3": 9.5 - 10,
            "st5-l03-q1": 4 / 10,
            "st5-l03-q3": 0.5**4,
            "st5-l04-q1": 1 - 0.95,
            "st5-l04-q3": 1.96 * 4 / math.sqrt(64),
            "st5-l05-q1": 16 - 1,
            "st5-l05-q3": 2.064 * 10 / math.sqrt(25),
            "st5-l06-q1": draws.count(3) / len(draws),
            "st5-l06-q3": pvariance(resample_means([0, 2])),
        })

    def test_engineering_inference(self):
        batches = [batch for batch in range(8) for _ in range(5)]
        self.check_keys(ST, "13-inference-for-engineering-decisions", {
            "st13-l01-q3": (11 - 1) * 4 / 5,
            "st13-l02-q3": 100 * (1 - 2 * 0.025),
            "st13-l03-q3": next(n for n in range(1, 100) if 1 - 0.9**n >= 0.95),
            "st13-l04-q3": len(set(batches)),
        })


if __name__ == "__main__":
    unittest.main()
