"""Cross-course checks. Fixed references cover direct readings and qualitative counts.
Revisit the reference whenever the corresponding exercise data change.
"""
from math import ceil, comb, exp, log, pi, sqrt
from graphlib import TopologicalSorter
import unittest

import yaml

if __package__:
    from .test_exam_numeric_keys import COURSES, LA, ST, quizzes
else:
    from test_exam_numeric_keys import COURSES, LA, ST, quizzes


# The other three chapters are checked by test_exam_numeric_keys.py.
REFERENCES = {
    'number-fields-q1': pow(2,-1,5),
    'number-fields-q3': 3**2+4**2,
    'number-fields-independent-q1': abs(3-4j)**2,
    'bounds-sup-inf-q1': 3,
    'bounds-sup-inf-q3': 0,
    'bounds-sup-inf-independent-q1': 4,
    'functions-and-completeness-q1': 0,
    'functions-and-completeness-q3': 2**2,
    'functions-and-completeness-independent-q1': 2*2-(-2),
    'linear-systems-start-p1': int(2*2==5),
    'gauss-jordan-start-p1': 1,
    'ch2-l04-q4': 1+1,
    'ch3-l01-q1': 4-(-2)*3,
    'ch3-l01-q3': 2*3-1,
    'cofactor-expansion-start-p1': (-1)**3,
    'ch3-l02-q1': 2*3*2+1,
    'ch3-l02-q3': 3*1*(-1)*2,
    'ch3-l03-q1': 1*(20-14)-2*(8-7)+3*(4-5),
    'ch3-l03-q3': -5*4,
    'ch3-l04-q1': 2**3*3,
    'ch3-l04-q2': 3/(-2),
    'det-applications-start-p1': 3*2/2,
    'ch3-l05-q1': 1/(9-8),
    'ch3-l05-q2': 4*3/2,
    'determinant-theory-start-p1': 0,
    'determinant-theory-q1': (-1)**1,
    'determinant-theory-q3': 2**3,
    'determinant-theory-independent-q1': 6*(-1)**2,
    'determinant-review-q1': abs(-3),
    'determinant-review-q3': (-2)**2,
    'ch4-l03-q3': 2,
    'subspaces-q1': 0,
    'subspaces-q3': 2,
    'subspaces-independent-q1': 2,
    'span-and-generators-q1': 2-3*2,
    'span-and-generators-q3': 1,
    'span-and-generators-independent-q1': 2,
    'linear-independence-q1': 2,
    'linear-independence-q3': 4-2*3,
    'bases-coordinates-dimension-start-p1': (3+1)/2,
    'bases-coordinates-dimension-q1': -1-4,
    'bases-coordinates-dimension-q3': 0,
    'bases-coordinates-dimension-independent-q1': -1,
    'linear-maps-and-rank-start-p1': 1,
    'ch4-projection-transfer': 1,
    'linear-maps-and-rank-q1': 1,
    'linear-maps-and-rank-q3': 5-3,
    'linear-maps-and-rank-independent-q1': 1,
    'wronskian-and-function-bases-q1': 4*exp(0),
    'wronskian-and-function-bases-q3': 2,
    'wronskian-and-function-bases-independent-q1': 3-1,
    'subspace-sums-and-intersections-start-p1': 0,
    'subspace-sums-and-intersections-q1': 1,
    'subspace-sums-and-intersections-q3': 2+2-1,
    'subspace-sums-and-intersections-independent-q1': 2+2-1,
    'inner-product-axioms-q1': ((1+1j)*(-1j)+2*(1+1j)).real,
    'inner-product-axioms-q3': 1+1+4,
    'inner-product-axioms-independent-q1': (2+1j*(-3j)).real,
    'inner-product-on-functions-start-p1': 0,
    'inner-product-on-functions-q1': 6*(1/6),
    'inner-product-on-functions-q3': 0,
    'inner-product-on-functions-independent-q1': 1/2,
    'gram-matrix-start-p1': 1*4-2**2,
    'gram-matrix-q1': 2*2-1,
    'gram-matrix-q3': 0,
    'gram-matrix-independent-q1': 2*2,
    'orthogonality-and-orthogonal-bases-q1': 1+4+1,
    'orthogonality-and-orthogonal-bases-q3': 16/3-4*(4/3),
    'orthogonality-and-orthogonal-bases-independent-q1': 2,
    'trigonometric-basis-start-p1': 0,
    'trigonometric-basis-q1': 1+2*3,
    'trigonometric-basis-q3': -3*pi/pi,
    'trigonometric-basis-independent-q1': 3,
    'positive-definite-inner-products-q1': 6-1,
    'positive-definite-inner-products-q3': 3,
    'positive-definite-inner-products-independent-q1': 2+5*(-2)**2,
    'norm-cauchy-angle-q1': 5+5,
    'norm-cauchy-angle-q3': 9+16,
    'norm-cauchy-angle-independent-q1': 4/2,
    'orthogonal-coordinates-start-p1': 8/4,
    'ch5-residual-transfer': (1+4+1)/3,
    'orthogonal-coordinates-q1': -6+4,
    'orthogonal-coordinates-q3': 100+25+4,
    'orthogonal-coordinates-independent-q1': -4/2,
    'projection-onto-line-start-p1': 3,
    'projection-onto-line-fit-check': 1,
    'projection-onto-line-q1': 6/2,
    'projection-onto-line-q3': 1+1+25,
    'projection-onto-line-independent-q1': sqrt(9+16),
    'gram-schmidt-fit-check': 8,
    'gram-schmidt-q1': -1+0+0+0,
    'gram-schmidt-q3': 4+1+1+9,
    'gram-schmidt-independent-q1': 1,
    'orthogonal-complements-start-p1': 3-1,
    'orthogonal-complements-fit-check': (1-10+3)/6,
    'orthogonal-complements-q1': 1,
    'orthogonal-complements-q3': 5-2,
    'projection-onto-subspace-fit-check': 6-1.5,
    'projection-onto-subspace-q1': 0,
    'projection-onto-subspace-q3': 2*2-1,
    'projection-onto-subspace-independent-q1': 4,
    'radians-period-frequency-q1': 16*pi/(2*pi),
    'radians-period-frequency-q3': 1000/8,
    'radians-period-frequency-q4': -4,
    'radians-period-frequency-independent-q1': 10*pi/(2*pi),
    'calculus-quadratic-prerequisites-q1': -3**2,
    'calculus-quadratic-prerequisites-q3': 4,
    'calculus-quadratic-prerequisites-q4': 5,
    'calculus-quadratic-prerequisites-independent-q1': 6/2,
    'covariance-centering-whitening-q1': 4/2,
    'covariance-centering-whitening-q3': 1,
    'covariance-centering-whitening-q4': 3,
    'covariance-centering-whitening-independent-q1': 4,
    'complex-polar-exponentials-q1': -2,
    'complex-polar-exponentials-q3': 0,
    'complex-polar-exponentials-q4': 4,
    'complex-polar-exponentials-independent-q1': -1,
    'network-and-input-output-models-q1': 6*2,
    'network-and-input-output-models-q3': 12/4,
    'network-and-input-output-models-q4': 10-6,
    'network-and-input-output-models-independent-q1': 6/(1-1/4),
    'stochastic-matrices-and-markov-q1': 100*7/10,
    'stochastic-matrices-and-markov-q3': 100*3/5,
    'stochastic-matrices-and-markov-q4': 100*(.3+.5*.3),
    'stochastic-matrices-and-markov-independent-q1': 1/4,
    'four-fundamental-subspaces-q1': 3-1,
    'four-fundamental-subspaces-q3': 2*3,
    'four-fundamental-subspaces-q4': 5,
    'four-fundamental-subspaces-independent-q1': 4-2,
    'transition-and-affine-transformations-q1': -1,
    'transition-and-affine-transformations-q3': 2,
    'transition-and-affine-transformations-q4': -2,
    'transition-and-affine-transformations-independent-q1': 2+3,
    'cumulative-algebra-checkpoint-q1': 9/3,
    'cumulative-algebra-checkpoint-q2': -6,
    'cumulative-algebra-checkpoint-q4': 4-1,
    'cumulative-algebra-checkpoint-q5': 2,
    'least-squares-with-qr-q1': 2,
    'least-squares-with-qr-q3': 0,
    'least-squares-with-qr-q4': 4.5,
    'least-squares-with-qr-independent-q1': 6/2,
    'functionals-and-ridge-q1': 2,
    'functionals-and-ridge-q3': 2+2,
    'functionals-and-ridge-q4': 2*(6/6),
    'functionals-and-ridge-independent-q1': 12/6,
    'singular-value-decomposition-q1': sqrt(9),
    'singular-value-decomposition-q3': 2,
    'singular-value-decomposition-q4': 6,
    'singular-value-decomposition-independent-q1': sqrt(9),
    'polynomial-approximation-by-projection-q1': 1,
    'polynomial-approximation-by-projection-q3': 8,
    'polynomial-approximation-by-projection-q4': 18,
    'polynomial-approximation-by-projection-independent-q1': 1,
    'moore-penrose-pseudoinverse-q1': 3,
    'moore-penrose-pseudoinverse-q3': 2*3**2,
    'moore-penrose-pseudoinverse-q4': 2,
    'moore-penrose-pseudoinverse-independent-q1': 4/2,
    'principal-component-analysis-q1': 100*18/20,
    'principal-component-analysis-q3': 3,
    'principal-component-analysis-q4': (-4)**2,
    'principal-component-analysis-independent-q1': 3/(3+1),
    'nonnegative-matrix-factorization-q1': 0,
    'nonnegative-matrix-factorization-q3': 2,
    'nonnegative-matrix-factorization-q4': 15/5,
    'nonnegative-matrix-factorization-independent-q1': 3+5+6+10,
    'fourier-series-coefficients-q1': 4,
    'fourier-series-coefficients-q3': 4**2,
    'fourier-series-coefficients-q4': (9+16)/2,
    'fourier-series-coefficients-independent-q1': 2,
    'dft-sampling-eeg-q1': 10/.5,
    'dft-sampling-eeg-q3': 128/2,
    'dft-sampling-eeg-q4': 3+0-3+0,
    'dft-sampling-eeg-independent-q1': 4*32/16,
    'linear-programming-geometry-q1': 10,
    'linear-programming-geometry-q3': 4-4,
    'linear-programming-geometry-q4': 8+3,
    'linear-programming-geometry-independent-q1': 2*3,
    'simplex-slack-dual-q1': min(4,2),
    'simplex-slack-dual-q3': 4*2+2,
    'simplex-slack-dual-q4': 4*3,
    'simplex-slack-dual-independent-q1': 8-(4+2),
    'pivoting-and-iterative-solvers-q1': 13,
    'pivoting-and-iterative-solvers-q3': 8,
    'pivoting-and-iterative-solvers-q4': 6*(6-8/3)/4,
    'pivoting-and-iterative-solvers-independent-q1': 3,
    'power-method-q1': 5,
    'power-method-q3': 4,
    'power-method-q4': 5,
    'ai-la-1-q1': 2,
    'ai-la-2-q1': 2,
    'ai-la-3-q1': 2,
    'ai-la-3-q2': ((-1-1)**2+(3-1)**2)/2,
    'ai-la-4-q1': 1,
    'ai-la-4-q2': .5,
    'ai-la-5-q1': 6,
    'ai-la-5-q2': (4+0)/2,
    'st1-l01-q2': abs(17-12),
    'st1-l02-q2': 24/3,
    'st1-l02-q3': (6+9+15)/3,
    'st1-l04-q2': .3*10+.7*20,
    'st1-l05-p1': 4/10,
    'st1-l05-q2': 12/40,
    'st1-l05-q3': .25/5,
    'st1-l06-q1': (6+8)/2,
    'st1-l06-q3': (2*10+8*20)/10,
    'st1-l07-q1': (4+0+4)/2,
    'st1-l07-q3': (12+16)/2-(2+4)/2,
    'st1-l08-q1': 270/20,
    'st1-l08-q2': 15.5-11,
    'st1-l08-q3': (270+10)/20,
    'st2-l01-q1': 1-.3,
    'st2-l01-q3': .5+.4-.2,
    'st2-l02-q1': 10**3,
    'st2-l02-q2': comb(6,2),
    'st2-l03-q1': .1,
    'st2-l03-q3': .4*.25,
    'st2-l04-q1': .4*.5,
    'st2-l05-q1': (.02+.08)/2,
    'st2-l05-q3': .25*.4+.75*.08,
    'st2-l06-q1': .1*.8+.9*.2,
    'st2-l06-q3': .16/(.16+.16),
    'st3-l01-q1': .75,
    'st3-l01-q3': .8-.3,
    'st3-l02-q1': .4,
    'st3-l02-q3': 1-.15-.35,
    'st3-l03-q1': 1-.3,
    'st3-l03-q2': .5**3,
    'st3-l03-q3': 4*.25*.75**3,
    'st3-l04-q1': 3*2,
    'st3-l04-q3': exp(-2),
    'st3-l05-q1': 1/.5,
    'st3-l05-q2': 0,
    'st3-l05-q3': (7-4)/6,
    'st3-l06-q1': (14-10)/2,
    'st3-l06-q3': 1/2,
    'st3-l07-q3': comb(4,2)/comb(6,2),
    'st4-l01-q1': 2*3+1,
    'st4-l01-q3': 4*.25,
    'st4-l02-q1': .2*.8,
    'st4-l02-q3': 9*4,
    'st4-l03-q1': .4+.2,
    'st4-l03-q3': .2/.6,
    'st4-l04-q1': 2+3+2*1,
    'st4-l04-q3': (4+4+2*2)/4,
    'st4-l05-q3': 9/100,
    'st4-l06-q1': 12/sqrt(36),
    'st4-l06-q3': 8/2*(5-2)/(5-1),
    'st6-l02-q1': int(.04<=.05),
    'st6-l02-q3': .5**5,
    'st6-l03-q1': 1-.2,
    'st6-l03-q3': ceil(((1.645+.842)*4/2)**2),
    'st6-l04-q1': (11-10)/(5/sqrt(25)),
    'st6-l04-q3': 3/(6/sqrt(9)),
    'st6-l05-q2': 12-1,
    'st6-l05-q3': 16/16+16/16,
    'st6-l06-q1': 3/6,
    'st6-l06-q2': .05/10,
    'st6-l06-q3': sum([.005<=.05/3,.02<=.05/2,.04<=.05]),
    'st6-l07-q3': 2*.5**6,
    'st7-l01-q1': 6/sqrt(4*9),
    'st7-l01-q3': -12/sqrt(16*25),
    'st7-l02-q1': 1+2*3,
    'st7-l02-q3': 8-15/5*2,
    'st7-l03-q1': 12-10,
    'st7-l03-q2': 1-5/20,
    'st7-l03-q3': 6-2,
    'st7-l04-q2': 1/5,
    'st7-l04-q3': 1/5+1/10,
    'st7-l05-q2': (2+0+1)/3,
    'st7-l05-q3': sqrt((4+4)/2),
    'st7-l06-q1': (1+1+3)/3,
    'st7-l06-q3': 1+1+1,
    'st8-l01-q1': 100*.3,
    'st8-l01-q3': 2*25/30,
    'st8-l02-q1': 30*20/100,
    'st8-l02-q2': (3-1)*(4-1),
    'st8-l02-q3': sqrt(9/100),
    'st8-l03-q1': 16,
    'st8-l03-q3': (30/2)/2,
    'st8-l04-q1': 14-4*5/2,
    'st8-l04-q3': 1+4-3,
    'st8-l05-q1': 20-4,
    'st8-l05-q3': 1/(1-.8),
    'st8-l06-q2': 2*3*4,
    'st8-l06-q3': ceil(63/.9),
    'st9-l01-q1': 1/.2,
    'st9-l01-q3': comb(3,2)/comb(8,2),
    'st9-l02-q1': 1/2,
    'st9-l02-q2': 2*6,
    'st9-l02-q3': 3/2**2,
    'st9-l03-q1': 4,
    'st9-l03-q3': (3+2)/(3+2+2+3),
    'st9-l04-q1': .8/(1-.8),
    'st9-l04-q3': -log(.5),
    'st9-l05-q1': 18,
    'st9-l05-q3': (9-4)-(5-2),
    'st10-l01-q1': 8,
    'st10-l01-q3': 27,
    'st10-l02-q1': 3/(3+9),
    'st10-l02-q3': 2*2/(2*2+4),
    'st10-l03-q1': .2,
    'st10-l03-q3': (2+6+8+8)/4,
    'st10-l04-q1': 3,
    'st10-l04-q3': .5+(1+1/4)*.4,
    'st11-l01-q3': 7/20,
    'st11-l02-q3': 4/100,
    'st11-l03-q3': 3*.2**2*.8+.2**3,
    'st11-l04-q3': 4/50,
    'st12-l01-q3': 100*2/(2+8),
    'st12-l02-q3': 10+3*1.128/1.128,
    'st12-l03-q3': .1+3*sqrt(.1*.9/400),
    'st12-l04-q3': .6/(3*.1),
    'st12-l05-q3': (14+24-10-12)/2,
    'st12-l06-q3': 2/500,
    'st14-l01-q3': 5,
    'st14-l03-q3': (9-1)/(9+1),
    'st14-l04-q3': 100*(-.4)**2,
    'st14-l05-q3': 8,
    'st15-l01-q3': -3-(-1),
    'st15-l02-q3': 3+.5*4,
    'st15-l03-q3': 1/(1+3),
    'st15-l04-q3': 1-.5**2,
    'st15-l05-q3': 3/2*(1-3/9),
    'st16-l01-q2': 19,
    'st14-l02-q3': 8-1,
    'st16-l03-q2': 11,
    'st17-l01-q2': 20-1,
    'st17-l02-q2': 5-1,
    'st17-l03-q2': 1,
    'st18-l01-q2': 4.5,
    'st18-l02-q2': -3,
    'st18-l03-q2': 1+2*2,
}


class CourseReview(unittest.TestCase):
    def test_three_level_practice(self):
        labels = (("ساده", "متوسط", "دشوار"), ("Basic", "Intermediate", "Challenge"))
        for course, expected in ((LA, 73), (ST, 93)):
            count = 0
            for path in (COURSES / course / "chapters").glob("*.lmd"):
                for lesson in path.read_text(encoding="utf-8").split("@@@ lesson\n")[1:]:
                    count += 1
                    parts = lesson.split("@@@ fa\n", 1)[1].split("@@@ en\n", 1)
                    for body, levels in zip(parts, labels, strict=True):
                        with self.subTest(lesson=lesson.splitlines()[0], levels=levels):
                            lines = iter(body.splitlines())
                            for level in levels:
                                prefix = f"**{level}.**"
                                line = next((s for s in lines if s.startswith(prefix)), "")
                                self.assertTrue(line[len(prefix):].strip(), level)
            self.assertEqual(count, expected)

    def test_linear_algebra_array_answers(self):
        def mv(matrix, vector):
            return [sum(x*y for x, y in zip(row, vector, strict=True)) for row in matrix]

        def mm(a, b):
            columns = [mv(a, col) for col in zip(*b, strict=True)]
            return [list(row) for row in zip(*columns, strict=True)]

        systems = {
            "ch1-l01-q2": ([[2, 1], [1, -1]], [5, 1]),
            "ch1-l02-q2": ([[1, 1, 1], [0, 1, -1], [0, 0, 2]], [6, -1, 6]),
            "ch1-l02-q3": ([[1, 1, 1], [2, 1, -1], [1, -1, 2]], [2, 2, 5]),
            "ch1-l03-q4": ([[1, 2], [3, -1]], [5, 1]),
            "ch2-l03-q3": ([[3, 2], [4, 3]], [7, 10]),
            "ch4-l03-q1": ([[2, -1], [1, 2]], [0, 5]),
        }
        inverses = {"ch2-l03-q1": [[3, 2], [4, 3]], "ch2-l04-q2": [[1, 0], [5, 1]]}
        identity = [[1, 0], [0, 1]]
        # Central differences with unit step are exact for this quadratic.
        def loss(x, y):
            return (2*x + y)**2 + y**2

        expected = {
            "ch2-l01-q1": mm([[2, 1], [0, 3]], [[1, -1], [2, 0]]),
            "ch2-l01-q3": mv([[1, 2], [3, -1]], [2, 1]),
            "ch2-l02-q2": [list(r) for r in zip([1, 0, -2], [3, 4, 5])],
            "ch2-l04-q1": identity[::-1],
            "ch2-l04-q3": mm([[1, 0], [-6/2, 1]], [[2, 1], [6, 5]]),
            "ch4-l01-q1": [u + 2*v for u, v in zip([2, 0, -1], [1, 3, 2])],
            "ch4-l01-q4": [(b-a)/3 for a, b in zip([1, -1, 2], [7, 2, -4])],
            "ai-la-2-q2": [(loss(1, 1)-loss(-1, 1))/2, (loss(0, 2)-loss(0, 0))/2],
        }
        seen = set()
        for path in (COURSES / LA / "chapters").glob("*.lmd"):
            for lesson in path.read_text(encoding="utf-8").split("@@@ lesson\n")[1:]:
                for q in quizzes(lesson.split("@@@ en\n", 1)[0]):
                    if q["type"] not in ("matrix", "vector"):
                        continue
                    key, answer = q["id"], q["answer"]
                    seen.add(key)
                    with self.subTest(quiz=key):
                        if key in systems:
                            matrix, target = systems[key]
                            self.assertEqual(mv(matrix, answer), target)
                        elif key in inverses:
                            self.assertEqual(mm(inverses[key], answer), identity)
                            self.assertEqual(mm(answer, inverses[key]), identity)
                        else:
                            self.assertEqual(answer, expected[key])
        self.assertEqual(seen, systems.keys() | inverses.keys() | expected.keys())

    def test_bilingual_quizzes_and_prerequisites(self):
        covered = set()
        for course, counts in [(LA, (73, 219)), (ST, (93, 152))]:
            graph = {}
            seen = set()
            numeric = 0
            for path in sorted((COURSES / course / "chapters").glob("*.lmd")):
                for lesson in path.read_text(encoding="utf-8").split("@@@ lesson\n")[1:]:
                    meta = yaml.safe_load(lesson.split("@@@", 1)[0])
                    slug = meta["slug"]
                    self.assertNotIn(slug, graph)
                    graph[slug] = meta.get("requires") or []
                    fa, en = lesson.split("@@@ fa\n", 1)[1].split("@@@ en\n", 1)
                    primary, translated = quizzes(fa), quizzes(en)
                    self.assertEqual([q["id"] for q in primary],
                                     [q["id"] for q in translated], slug)
                    for q, other in zip(primary, translated):
                        key = q["id"]
                        self.assertNotIn(key, seen)
                        seen.add(key)
                        kind = q["type"]
                        if kind == "numeric":
                            numeric += 1
                            if (course, path.name[:2]) not in {(LA, "09"), (ST, "05"), (ST, "13")}:
                                self.assertNotIn(key, covered)
                                covered.add(key)
                                self.assertAlmostEqual(q["answer"], REFERENCES[key],
                                                       delta=1e-6, msg=key)
                        with self.subTest(course=course, quiz=key):
                            for locale, block in (("fa", q), ("en", other)):
                                self.assertTrue(str(block.get("explain") or "").strip(),
                                                f"{key}: missing {locale} explanation")
                            self.assertEqual(other.get("type", kind), kind)
                            self.assertEqual(other.get("answer", q["answer"]), q["answer"])
                            for data in (q, {**q, **other}):
                                if kind == "tf":
                                    self.assertIsInstance(data["answer"], bool)
                                if kind in ("multi", "mcq"):
                                    choices = data["choices"]
                                    self.assertEqual(len(choices), len(q["choices"]))
                                    self.assertEqual(len(set(map(str, choices))), len(choices))
                                    indices = data["answer"] if kind == "multi" else [data["answer"]]
                                    self.assertTrue(indices)
                                    self.assertEqual(len(indices), len(set(indices)))
                                    for i in indices:
                                        self.assertIn(i, range(len(choices)))
            self.assertEqual((len(graph), numeric), counts)
            self.assertEqual(set(TopologicalSorter(graph).static_order()), set(graph))
        self.assertEqual(covered, set(REFERENCES))


if __name__ == "__main__":
    unittest.main()
