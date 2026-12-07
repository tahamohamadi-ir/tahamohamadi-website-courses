"""Independent arithmetic and LMD structural regression checks for the statistics draft."""
import unittest
from pathlib import Path
from statistics import mean, median, multimode, variance, stdev
from lmdkit import check_course, build

ROOT = Path(__file__).resolve().parents[1]
DRAFT = ROOT / "courses" / "statistics-and-probability"

class StatisticsDraftTests(unittest.TestCase):
    def test_draft_structure(self):
        report = check_course(DRAFT)
        self.assertEqual(report.errors, [])
        self.assertEqual(build(DRAFT).count("@@@ lesson\n"), 93)

    def test_engineering_and_inference_examples(self):
        from math import ceil, comb, exp, log, sqrt

        self.assertAlmostEqual(7 / 20, 0.35)
        self.assertAlmostEqual(4 / 100, 0.04)
        self.assertAlmostEqual(sum(comb(3, k) * .2**k * .8**(3-k) for k in (2, 3)), .104)
        self.assertAlmostEqual(4 / 50, .08)
        self.assertEqual(100 * 2 / (2 + 8), 20)
        self.assertEqual(10 + 3 * 1.128 / 1.128, 13)
        self.assertAlmostEqual(.10 + 3 * sqrt(.10 * .90 / 400), .145)
        self.assertAlmostEqual(min(10.6 - 10, 10 - 9.4) / (3 * .10), 2)
        self.assertEqual(mean([14, 24]) - mean([10, 12]), 8)
        self.assertAlmostEqual(2 / 500, .004)
        self.assertEqual((11 - 1) * 4 / 5, 8)
        self.assertAlmostEqual(100 * (1 - 2 * .025), 95)
        self.assertEqual(ceil(log(.05) / log(.90)), 29)
        self.assertTrue(1 - .95**58 < .95 <= 1 - .95**59)
        self.assertAlmostEqual(40 * exp(-1.96 * 2 / 40), 36.27, places=2)
        self.assertAlmostEqual(40 * exp(1.96 * 2 / 40), 44.12, places=2)
        self.assertLess(-3, 1 - 1.645 * .7)
        self.assertLess(1 + 1.645 * .7, 3)

    def test_cognitive_statistics_examples(self):
        from math import prod, sqrt

        change = [4, 1, 3, 2, 5]
        paired_se = sqrt(variance(change) / len(change))
        self.assertAlmostEqual(mean(change) / paired_se, 4.242641, places=6)
        self.assertAlmostEqual(mean(change) - 2.776445 * paired_se, 1.036757, places=6)

        first = [10, 11, 12, 13, 14]
        second = [9, 12, 15, 18, 21, 24, 27]
        v1 = variance(first) / len(first)
        v2 = variance(second) / len(second)
        self.assertAlmostEqual((mean(first) - mean(second)) / sqrt(v1 + v2), -2.353394, places=6)
        self.assertAlmostEqual((v1 + v2)**2 / (v1**2 / 4 + v2**2 / 6), 6.969072, places=6)

        self.assertEqual((5 - 1) / 6, 2 / 3)
        self.assertAlmostEqual((.6 - .5 * .6)**2 / (1 - .5**2), .12)
        self.assertEqual(30 * 20 / (10 * 20), 60 * 30 / (20 * 30))
        self.assertEqual(mean([1, 3, 2, 4]) - mean([0, 1, 2, 1]), 1.5)
        self.assertAlmostEqual(1 / prod(1 + root for root in (1, .25)), .4)
        self.assertAlmostEqual(sum(root / (1 + root) for root in (1, .25)), .7)
        self.assertAlmostEqual(.8 * .6, .48)
        self.assertAlmostEqual(3 / 2 * (1 - 3 / 6), .75)

    def test_software_chapters_are_independent(self):
        import json
        import re

        manifest = json.loads((DRAFT / "course.json").read_text(encoding="utf-8"))
        tool_chapters = {}
        for file in manifest["files"]:
            if not file.startswith("chapters/"):
                continue
            content = (DRAFT / file).read_text(encoding="utf-8")
            for lesson in content.split("@@@ lesson\n")[1:]:
                slug = re.search(r'^slug: "([^"]+)"', lesson, re.M)[1]
                chapter = re.search(r'^chapter: "([^"]+)"', lesson, re.M)[1]
                requires = json.loads(re.search(r'^requires: (.*)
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

    def test_distribution_examples(self):
        from fractions import Fraction as F
        from itertools import product
        from math import comb, exp, factorial
        from statistics import NormalDist
        outcomes = list(product((0,1), repeat=2))
        self.assertEqual(F(sum(sum(x)<=1 for x in outcomes), len(outcomes)), F(3,4))
        self.assertEqual(F(8,10)-F(3,10), F(1,2))
        self.assertEqual(sum(map(F, ("0.2","0.3","0.4","0.1"))), 1)
        self.assertEqual(1-F(15,100)-F(35,100), F(1,2))
        def binomial(n,k,p):
            return comb(n,k)*p**k*(1-p)**(n-k)
        self.assertEqual(binomial(5,2,F(1,5)), F("0.2048"))
        self.assertEqual(1-F(4,5)**5, F("0.67232"))
        self.assertEqual(binomial(4,1,F(1,4)), F("0.421875"))
        self.assertEqual([binomial(4,k,F(1,5)) for k in range(5)],
                         list(map(F, ("0.4096","0.4096","0.1536","0.0256","0.0016"))))
        self.assertAlmostEqual(exp(-1)/factorial(2), 0.183940, places=6)
        self.assertAlmostEqual(exp(-2), 0.135335, places=6)
        self.assertEqual(F(3,6), F(1,2))
        normal = NormalDist(10,2)
        self.assertAlmostEqual(normal.cdf(12)-normal.cdf(8), 0.6826894921370859)
        self.assertEqual(F(comb(16,3),comb(20,3)), F(28,57))
        self.assertEqual(F(comb(4,2),comb(6,2)), F(2,5))

    def test_expectation_covariance_examples(self):
        from fractions import Fraction as F
        from itertools import combinations
        from math import sqrt
        xs = [0,1,2]
        ps = [F(1,2),F(3,10),F(1,5)]
        mu = sum(x*p for x,p in zip(xs,ps))
        self.assertEqual(mu,F(7,10))
        self.assertEqual(10+4*mu,F(64,5))
        self.assertEqual(sum(p*(x-mu)**2 for x,p in zip(xs,ps)),F(61,100))
        self.assertEqual(F(1,5)*F(4,5),F(4,25))
        joint = {(0,0):F(4,10),(0,1):F(2,10),(1,0):F(1,10),(1,1):F(3,10)}
        ex = sum(x*p for (x,y),p in joint.items())
        ey = sum(y*p for (x,y),p in joint.items())
        exy = sum(x*y*p for (x,y),p in joint.items())
        self.assertEqual(ex,F(2,5))
        self.assertEqual(ey,F(1,2))
        self.assertEqual(joint[(1,1)]/ey,F(3,5))
        self.assertEqual(joint[(0,1)]/(1-ex),F(1,3))
        cov = exy-ex*ey
        self.assertEqual(cov,F(1,10))
        self.assertAlmostEqual(float(cov)/sqrt(float(ex*(1-ex)*ey*(1-ey))),0.408248290463863)
        self.assertEqual(F(4+4+2*2,4),3)
        self.assertEqual(F(24,100)/100,F(24,10000))
        self.assertEqual(F(24,10000)/F(1,100),F(24,100))
        self.assertEqual(F(9,100),F("0.09"))
        self.assertEqual(8/sqrt(16),2)
        self.assertEqual(8/sqrt(64),1)
        self.assertEqual(12/sqrt(36),2)
        population = [-4,-2,0,2,4]
        averages = [F(a+b,2) for a,b in combinations(population,2)]
        self.assertEqual(sum(x*x for x in population)/5,8)
        self.assertEqual(sum(averages)/len(averages),0)
        self.assertEqual(sum(x*x for x in averages)/len(averages),3)
        self.assertEqual(F(8,2)*F(5-2,5-1),3)

    def test_estimation_examples(self):
        from fractions import Fraction as F
        from itertools import product
        from math import sqrt
        from random import Random
        from statistics import mean, pstdev, stdev, quantiles
        self.assertEqual(F(6,40),F(3,20))
        self.assertEqual(mean([0,2,1,3,4]),2)
        self.assertEqual(3+(-2)**2,7)
        self.assertEqual(F(19,2)-10,F(-1,2))
        def likelihood(p):
            return p**3*(1-p)
        self.assertEqual(likelihood(F(1,2)),F(1,16))
        self.assertEqual(likelihood(F(3,4)),F(27,256))
        self.assertEqual(max(range(101),key=lambda k:likelihood(F(k,100))),75)
        self.assertEqual(F(1,2)**4,F(1,16))
        self.assertAlmostEqual(1.96*4/sqrt(64),0.98)
        self.assertAlmostEqual(20-2.306*6/sqrt(9),15.388)
        self.assertAlmostEqual(20+2.306*6/sqrt(9),24.612)
        z=1.96
        upper=z*z/(10+z*z)
        self.assertAlmostEqual(upper,0.27754,places=5)
        self.assertAlmostEqual(2.064*10/sqrt(25),4.128)
        for sample in ([2,4],[0,2]):
            means=[mean(v) for v in product(sample,repeat=2)]
            self.assertAlmostEqual(pstdev(means)**2,0.5)
            self.assertEqual(means.count(mean(sample)),2)
        x=[8,9,10,10,11,11,12,12,12,13,13,14,14,15,15,16,16,17,18,24]
        rng=Random(42)
        means=[mean(rng.choices(x,k=len(x))) for _ in range(10000)]
        q=quantiles(means,n=40,method="inclusive")
        self.assertLess(abs(mean(means)-mean(x)),0.05)
        self.assertLess(abs(stdev(means)-pstdev(x)/sqrt(len(x))),0.05)
        self.assertLess(q[0],mean(x))
        self.assertGreater(q[-1],mean(x))

    def test_hypothesis_examples(self):
        from fractions import Fraction as F
        from math import comb, sqrt, ceil, atan, pi
        from statistics import NormalDist, mean, variance
        def tail(n,k):
            return F(sum(comb(n,j) for j in range(k,n+1)),2**n)
        self.assertEqual(tail(10,8),F(56,1024))
        self.assertEqual(2*tail(10,8),F(7,64))
        self.assertEqual(tail(5,5),F(1,32))
        normal=NormalDist()
        critical=normal.inv_cdf(.95)
        self.assertAlmostEqual(1-normal.cdf(critical-2),.63876,places=5)
        self.assertAlmostEqual((1.645+.842)**2*4,24.740676)
        self.assertEqual(ceil((1.645+.842)**2*4),25)
        self.assertEqual((12-10)/(4/sqrt(16)),2)
        self.assertLess(2,2.131)
        self.assertAlmostEqual(12-2.131,9.869)
        self.assertAlmostEqual(12+2.131,14.131)
        d=[1,2,3,4,5]
        self.assertEqual(mean(d),3)
        self.assertEqual(variance(d),2.5)
        self.assertAlmostEqual(mean(d)/sqrt(variance(d)/5),4.242640687119285)
        v1=v2=.4
        self.assertAlmostEqual(2/sqrt(v1+v2),2.23606797749979)
        self.assertAlmostEqual((v1+v2)**2/(v1**2/9+v2**2/9),18)
        self.assertEqual(F(2,4),F(1,2))
        def holm(ps,alpha=F(1,20)):
            result=0
            for i,p in enumerate(sorted(ps)):
                if p>alpha/(len(ps)-i): break
                result+=1
            return result
        self.assertEqual(holm([F(1,100),F(3,100),F(4,100)]),1)
        self.assertEqual(holm([F(5,1000),F(2,100),F(4,100)]),3)
        self.assertEqual(2*tail(5,4),F(3,8))
        self.assertEqual(2*tail(6,6),F(1,32))

    def test_regression_capstone(self):
        import csv
        import runpy
        import io
        from contextlib import redirect_stdout
        from math import sqrt
        from statistics import mean, correlation, linear_regression
        with (DRAFT/"labs"/"regression-synthetic.csv").open(newline="",encoding="utf-8") as f:
            rows=list(csv.DictReader(f))
        train=[(int(r["load"]),int(r["latency_ms"])) for r in rows if r["split"]=="train"]
        test=[(int(r["load"]),int(r["latency_ms"])) for r in rows if r["split"]=="test"]
        self.assertEqual(len({r["id"] for r in rows}),8)
        x,y=zip(*train)
        fit=linear_regression(x,y)
        self.assertAlmostEqual(fit.slope,2)
        self.assertAlmostEqual(fit.intercept,1)
        self.assertAlmostEqual(correlation(x,y),20/sqrt(440))
        residuals=[b-fit.intercept-fit.slope*a for a,b in train]
        self.assertEqual(residuals,[1,-1,0,-1,1])
        self.assertEqual(sum(a*e for a,e in zip(x,residuals)),0)
        sse=sum(e*e for e in residuals)
        self.assertEqual(sse,4)
        self.assertAlmostEqual(1-sse/sum((v-mean(y))**2 for v in y),10/11)
        h=1/5+(1-mean(x))**2/10
        self.assertAlmostEqual(h,.6)
        self.assertAlmostEqual(1/(2*(4/3))*h/(1-h)**2,1.40625)
        self.assertAlmostEqual(linear_regression(x[1:],y[1:]).slope,2.5)
        self.assertAlmostEqual(3.182*sqrt(4/3*.2),1.643,places=3)
        self.assertAlmostEqual(3.182*sqrt(4/3*1.2),4.025,places=3)
        self.assertAlmostEqual(2/sqrt(4/30),sqrt(30))
        self.assertAlmostEqual(2-3.182*sqrt(4/30),.838,places=3)
        self.assertAlmostEqual(2+3.182*sqrt(4/30),3.162,places=3)
        errors=[b-fit.intercept-fit.slope*a for a,b in test]
        base=[b-mean(y) for a,b in test]
        self.assertEqual(mean(abs(e) for e in errors),1)
        self.assertEqual(sqrt(mean(e*e for e in errors)),1)
        self.assertAlmostEqual(mean(abs(e) for e in base),5/3)
        self.assertAlmostEqual(sqrt(mean(e*e for e in base)),sqrt(11/3))
        with redirect_stdout(io.StringIO()):
            result=runpy.run_path(str(DRAFT/"labs"/"regression_capstone.py"))
        self.assertEqual(result["train"],train)
        self.assertEqual(result["test"],test)

    def test_review_pack(self):
        import json
        from statistics import NormalDist
        data=json.loads((DRAFT/"assessments/question-bank.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["exams"]),13)
        questions=[q for e in data["exams"] for q in e["questions"]]
        self.assertEqual(len(questions),77)
        self.assertEqual(len({q["id"] for q in questions}),77)
        manifest=json.loads((DRAFT/"course.json").read_text(encoding="utf-8"))
        import re
        slugs=set()
        quiz_ids=set()
        for name in manifest["files"]:
            if not name.startswith("chapters/"): continue
            content=(DRAFT/name).read_text(encoding="utf-8")
            slugs.update(re.findall(r'^@@@ lesson\nslug: "([^"]+)"',content,re.M))
            for lesson in content.split("@@@ lesson\n")[1:]:
                fa,en=lesson.split("@@@ en\n",1)
                ids=lambda s:re.findall(r'(?m)^```quiz\nid: "([^"]+)"',s)
                self.assertEqual(ids(fa),ids(en))
                for qid in ids(fa):
                    self.assertNotIn(qid,quiz_ids)
                    quiz_ids.add(qid)
        self.assertEqual(len(slugs),93)
        self.assertEqual(len(quiz_ids),332)
        for q in questions:
            self.assertIn(q["lesson"],slugs)
            self.assertTrue(q["prompt"]["fa"] and q["prompt"]["en"])
            self.assertTrue(q["solution"]["fa"] and q["solution"]["en"])
            self.assertEqual(q["points"],4 if q["answer"] is None else 2)
        for lang in ("fa","en"):
            prompts = (DRAFT / f"assessments/QUESTIONS.{lang}.md").read_text(encoding="utf-8")
            answers = (DRAFT / f"assessments/ANSWERS.{lang}.md").read_text(encoding="utf-8")
            for exam in data["exams"]:
                for index, question in enumerate(exam["questions"], 1):
                    with self.subTest(locale=lang, question=question["id"]):
                        self.assertIn(f"{index}. {question['prompt'][lang]} ({question['points']})\n", prompts)
                        key = f"{index}. **{question['solution'][lang]}** · `{question['lesson']}`"
                        if question["answer"] is not None:
                            label = {"en": "Result", "fa": "نتیجه"}[lang]
                            key += f" · {label} `{question['answer']:.8g}`"
                        self.assertIn(key, answers.splitlines())
            self.assertTrue((DRAFT/f"review/FORMULAS.{lang}.md").is_file())
        z=NormalDist().inv_cdf(.95)
        self.assertAlmostEqual(1-NormalDist().cdf(z-3),.912315,places=6)

    def test_applied_inference_supplement(self):
        import runpy
        from fractions import Fraction as F
        from math import exp, erfc, sqrt
        lab=runpy.run_path(str(DRAFT/"labs"/"applied_inference.py"))
        g=lab["chi_square"]([18,22,20],[20,20,20])
        self.assertEqual(g,F(2,5))
        self.assertAlmostEqual(exp(-float(g)/2),.818730753)
        self.assertEqual(lab["chi_square"]([25,35],[30,30]),F(5,3))
        x,e=lab["independence"]([[30,10],[20,40]])
        self.assertEqual(e,[20,20,30,30])
        self.assertEqual(x,F(50,3))
        self.assertAlmostEqual(sqrt(float(x)/100),.40824829046)
        self.assertAlmostEqual(erfc(sqrt(float(x)/2)),.0000446,places=7)
        b,w,f=lab["anova"]([[2,3,4],[4,5,6],[6,7,8]])
        self.assertEqual((b,w,f),(24,6,12))
        self.assertAlmostEqual((1+float(f)/3)**-3,.008)
        self.assertEqual(b/(b+w),F(4,5))
        self.assertEqual(lab["rank_exact_no_ties"](3,3,0),F(1,10))
        beta,resid,sse=lab["orthogonal_regression"]()
        self.assertEqual(beta,[10,2,3])
        self.assertEqual(resid,[1,-1,-1,1])
        self.assertEqual(sse,4)
        n,power=lab["planning"]()
        self.assertEqual(n,63)
        self.assertGreaterEqual(power,.8)
        self.assertEqual(lab["chi_square"]([15,25,20],[20,20,20]),F(5,2))
        self.assertEqual(lab["anova"]([[4,6,8],[8,10,12],[12,14,16]])[2],12)

    def test_probability_models_supplement(self):
        import runpy
        from fractions import Fraction as F
        from math import exp, log, factorial
        lab=runpy.run_path(str(DRAFT/"labs"/"probability_models.py"))
        self.assertEqual(lab["geometric"](3,F(1,4)),F(9,64))
        self.assertEqual(lab["hypergeom"](10,4,3,2),F(3,10))
        self.assertEqual(sum(lab["hypergeom"](10,4,3,k) for k in range(4)),1)
        self.assertEqual(lab["hypergeom"](8,3,2,2),F(3,28))
        self.assertAlmostEqual(exp(-1),.367879,places=6)
        self.assertEqual(F(3,4),F(3,2**2))
        self.assertEqual(lab["beta_update"](2,3,10,7),(9,6,F(3,5),F(3,200)))
        self.assertEqual(lab["beta_update"](3,2,5,2)[2],F(1,2))
        self.assertEqual(F(factorial(14),factorial(8)*factorial(5)),18018)
        for x,expected in enumerate([.25,.5,.75]):
            self.assertAlmostEqual(lab["logistic"]((x-1)*log(3)),expected)
        self.assertAlmostEqual(-log(lab["logistic"](0)),.693147,places=6)
        self.assertEqual(lab["factorial_example"](),(18,32,8,8,(9,16,4)))

    def test_longitudinal_missing_supplement(self):
        import runpy
        from fractions import Fraction as F
        from math import sqrt
        lab=runpy.run_path(str(DRAFT/"labs"/"longitudinal_missing.py"))
        m,se=lab["paired_change"]([10,15,8,12],[13,19,11,16])
        self.assertEqual(m,3.5)
        self.assertAlmostEqual(se,sqrt(1/12))
        self.assertEqual(lab["icc"](4,6),F(2,5))
        self.assertEqual(lab["icc"](5,15),F(1,4))
        self.assertEqual(lab["random_intercept_prediction"](2,4,6,3),F(12,7))
        self.assertEqual(lab["bounded_mean"]([2,4,None,6,None],0,10),(F(12,5),F(32,5)))
        self.assertEqual(lab["bounded_mean"]([3,None,7,None],0,10)[0],F(5,2))
        self.assertEqual(lab["rubin"]([4,5,6],[F(1,4)]*3),(5,F(1,4),1,F(19,12)))
        self.assertEqual(lab["rubin"]([5,5,5],[F(1,4)]*3)[-1],F(1,4))
        self.assertEqual(lab["rubin"]([1,3,5],[1]*3)[2],4)
        self.assertEqual((12-1)*(3-1),22)
        with self.assertRaises(ValueError): lab["icc"](0,0)
        with self.assertRaises(ValueError): lab["rubin"]([1],[1])
        with self.assertRaises(ValueError): lab["bounded_mean"]([11,None],0,10)
, lesson, re.M)[1])
                tool_chapters[slug] = (chapter, requires)

        lab_chapters = {"ch16", "ch17", "ch18"}
        self.assertEqual(tool_chapters["reading-spss-t-output"][0], "ch16")
        for chapter in lab_chapters:
            self.assertEqual(sum(owner == chapter for owner, _ in tool_chapters.values()), 3)
        for chapter, requirements in tool_chapters.values():
            for requirement in requirements:
                prerequisite_chapter = tool_chapters[requirement][0]
                if prerequisite_chapter in lab_chapters:
                    self.assertEqual(chapter, prerequisite_chapter)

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

    def test_distribution_examples(self):
        from fractions import Fraction as F
        from itertools import product
        from math import comb, exp, factorial
        from statistics import NormalDist
        outcomes = list(product((0,1), repeat=2))
        self.assertEqual(F(sum(sum(x)<=1 for x in outcomes), len(outcomes)), F(3,4))
        self.assertEqual(F(8,10)-F(3,10), F(1,2))
        self.assertEqual(sum(map(F, ("0.2","0.3","0.4","0.1"))), 1)
        self.assertEqual(1-F(15,100)-F(35,100), F(1,2))
        def binomial(n,k,p):
            return comb(n,k)*p**k*(1-p)**(n-k)
        self.assertEqual(binomial(5,2,F(1,5)), F("0.2048"))
        self.assertEqual(1-F(4,5)**5, F("0.67232"))
        self.assertEqual(binomial(4,1,F(1,4)), F("0.421875"))
        self.assertEqual([binomial(4,k,F(1,5)) for k in range(5)],
                         list(map(F, ("0.4096","0.4096","0.1536","0.0256","0.0016"))))
        self.assertAlmostEqual(exp(-1)/factorial(2), 0.183940, places=6)
        self.assertAlmostEqual(exp(-2), 0.135335, places=6)
        self.assertEqual(F(3,6), F(1,2))
        normal = NormalDist(10,2)
        self.assertAlmostEqual(normal.cdf(12)-normal.cdf(8), 0.6826894921370859)
        self.assertEqual(F(comb(16,3),comb(20,3)), F(28,57))
        self.assertEqual(F(comb(4,2),comb(6,2)), F(2,5))

    def test_expectation_covariance_examples(self):
        from fractions import Fraction as F
        from itertools import combinations
        from math import sqrt
        xs = [0,1,2]
        ps = [F(1,2),F(3,10),F(1,5)]
        mu = sum(x*p for x,p in zip(xs,ps))
        self.assertEqual(mu,F(7,10))
        self.assertEqual(10+4*mu,F(64,5))
        self.assertEqual(sum(p*(x-mu)**2 for x,p in zip(xs,ps)),F(61,100))
        self.assertEqual(F(1,5)*F(4,5),F(4,25))
        joint = {(0,0):F(4,10),(0,1):F(2,10),(1,0):F(1,10),(1,1):F(3,10)}
        ex = sum(x*p for (x,y),p in joint.items())
        ey = sum(y*p for (x,y),p in joint.items())
        exy = sum(x*y*p for (x,y),p in joint.items())
        self.assertEqual(ex,F(2,5))
        self.assertEqual(ey,F(1,2))
        self.assertEqual(joint[(1,1)]/ey,F(3,5))
        self.assertEqual(joint[(0,1)]/(1-ex),F(1,3))
        cov = exy-ex*ey
        self.assertEqual(cov,F(1,10))
        self.assertAlmostEqual(float(cov)/sqrt(float(ex*(1-ex)*ey*(1-ey))),0.408248290463863)
        self.assertEqual(F(4+4+2*2,4),3)
        self.assertEqual(F(24,100)/100,F(24,10000))
        self.assertEqual(F(24,10000)/F(1,100),F(24,100))
        self.assertEqual(F(9,100),F("0.09"))
        self.assertEqual(8/sqrt(16),2)
        self.assertEqual(8/sqrt(64),1)
        self.assertEqual(12/sqrt(36),2)
        population = [-4,-2,0,2,4]
        averages = [F(a+b,2) for a,b in combinations(population,2)]
        self.assertEqual(sum(x*x for x in population)/5,8)
        self.assertEqual(sum(averages)/len(averages),0)
        self.assertEqual(sum(x*x for x in averages)/len(averages),3)
        self.assertEqual(F(8,2)*F(5-2,5-1),3)

    def test_estimation_examples(self):
        from fractions import Fraction as F
        from itertools import product
        from math import sqrt
        from random import Random
        from statistics import mean, pstdev, stdev, quantiles
        self.assertEqual(F(6,40),F(3,20))
        self.assertEqual(mean([0,2,1,3,4]),2)
        self.assertEqual(3+(-2)**2,7)
        self.assertEqual(F(19,2)-10,F(-1,2))
        def likelihood(p):
            return p**3*(1-p)
        self.assertEqual(likelihood(F(1,2)),F(1,16))
        self.assertEqual(likelihood(F(3,4)),F(27,256))
        self.assertEqual(max(range(101),key=lambda k:likelihood(F(k,100))),75)
        self.assertEqual(F(1,2)**4,F(1,16))
        self.assertAlmostEqual(1.96*4/sqrt(64),0.98)
        self.assertAlmostEqual(20-2.306*6/sqrt(9),15.388)
        self.assertAlmostEqual(20+2.306*6/sqrt(9),24.612)
        z=1.96
        upper=z*z/(10+z*z)
        self.assertAlmostEqual(upper,0.27754,places=5)
        self.assertAlmostEqual(2.064*10/sqrt(25),4.128)
        for sample in ([2,4],[0,2]):
            means=[mean(v) for v in product(sample,repeat=2)]
            self.assertAlmostEqual(pstdev(means)**2,0.5)
            self.assertEqual(means.count(mean(sample)),2)
        x=[8,9,10,10,11,11,12,12,12,13,13,14,14,15,15,16,16,17,18,24]
        rng=Random(42)
        means=[mean(rng.choices(x,k=len(x))) for _ in range(10000)]
        q=quantiles(means,n=40,method="inclusive")
        self.assertLess(abs(mean(means)-mean(x)),0.05)
        self.assertLess(abs(stdev(means)-pstdev(x)/sqrt(len(x))),0.05)
        self.assertLess(q[0],mean(x))
        self.assertGreater(q[-1],mean(x))

    def test_hypothesis_examples(self):
        from fractions import Fraction as F
        from math import comb, sqrt, ceil, atan, pi
        from statistics import NormalDist, mean, variance
        def tail(n,k):
            return F(sum(comb(n,j) for j in range(k,n+1)),2**n)
        self.assertEqual(tail(10,8),F(56,1024))
        self.assertEqual(2*tail(10,8),F(7,64))
        self.assertEqual(tail(5,5),F(1,32))
        normal=NormalDist()
        critical=normal.inv_cdf(.95)
        self.assertAlmostEqual(1-normal.cdf(critical-2),.63876,places=5)
        self.assertAlmostEqual((1.645+.842)**2*4,24.740676)
        self.assertEqual(ceil((1.645+.842)**2*4),25)
        self.assertEqual((12-10)/(4/sqrt(16)),2)
        self.assertLess(2,2.131)
        self.assertAlmostEqual(12-2.131,9.869)
        self.assertAlmostEqual(12+2.131,14.131)
        d=[1,2,3,4,5]
        self.assertEqual(mean(d),3)
        self.assertEqual(variance(d),2.5)
        self.assertAlmostEqual(mean(d)/sqrt(variance(d)/5),4.242640687119285)
        v1=v2=.4
        self.assertAlmostEqual(2/sqrt(v1+v2),2.23606797749979)
        self.assertAlmostEqual((v1+v2)**2/(v1**2/9+v2**2/9),18)
        self.assertEqual(F(2,4),F(1,2))
        def holm(ps,alpha=F(1,20)):
            result=0
            for i,p in enumerate(sorted(ps)):
                if p>alpha/(len(ps)-i): break
                result+=1
            return result
        self.assertEqual(holm([F(1,100),F(3,100),F(4,100)]),1)
        self.assertEqual(holm([F(5,1000),F(2,100),F(4,100)]),3)
        self.assertEqual(2*tail(5,4),F(3,8))
        self.assertEqual(2*tail(6,6),F(1,32))

    def test_regression_capstone(self):
        import csv
        import runpy
        import io
        from contextlib import redirect_stdout
        from math import sqrt
        from statistics import mean, correlation, linear_regression
        with (DRAFT/"labs"/"regression-synthetic.csv").open(newline="",encoding="utf-8") as f:
            rows=list(csv.DictReader(f))
        train=[(int(r["load"]),int(r["latency_ms"])) for r in rows if r["split"]=="train"]
        test=[(int(r["load"]),int(r["latency_ms"])) for r in rows if r["split"]=="test"]
        self.assertEqual(len({r["id"] for r in rows}),8)
        x,y=zip(*train)
        fit=linear_regression(x,y)
        self.assertAlmostEqual(fit.slope,2)
        self.assertAlmostEqual(fit.intercept,1)
        self.assertAlmostEqual(correlation(x,y),20/sqrt(440))
        residuals=[b-fit.intercept-fit.slope*a for a,b in train]
        self.assertEqual(residuals,[1,-1,0,-1,1])
        self.assertEqual(sum(a*e for a,e in zip(x,residuals)),0)
        sse=sum(e*e for e in residuals)
        self.assertEqual(sse,4)
        self.assertAlmostEqual(1-sse/sum((v-mean(y))**2 for v in y),10/11)
        h=1/5+(1-mean(x))**2/10
        self.assertAlmostEqual(h,.6)
        self.assertAlmostEqual(1/(2*(4/3))*h/(1-h)**2,1.40625)
        self.assertAlmostEqual(linear_regression(x[1:],y[1:]).slope,2.5)
        self.assertAlmostEqual(3.182*sqrt(4/3*.2),1.643,places=3)
        self.assertAlmostEqual(3.182*sqrt(4/3*1.2),4.025,places=3)
        self.assertAlmostEqual(2/sqrt(4/30),sqrt(30))
        self.assertAlmostEqual(2-3.182*sqrt(4/30),.838,places=3)
        self.assertAlmostEqual(2+3.182*sqrt(4/30),3.162,places=3)
        errors=[b-fit.intercept-fit.slope*a for a,b in test]
        base=[b-mean(y) for a,b in test]
        self.assertEqual(mean(abs(e) for e in errors),1)
        self.assertEqual(sqrt(mean(e*e for e in errors)),1)
        self.assertAlmostEqual(mean(abs(e) for e in base),5/3)
        self.assertAlmostEqual(sqrt(mean(e*e for e in base)),sqrt(11/3))
        with redirect_stdout(io.StringIO()):
            result=runpy.run_path(str(DRAFT/"labs"/"regression_capstone.py"))
        self.assertEqual(result["train"],train)
        self.assertEqual(result["test"],test)

    def test_review_pack(self):
        import json
        from statistics import NormalDist
        data=json.loads((DRAFT/"assessments/question-bank.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["exams"]),13)
        questions=[q for e in data["exams"] for q in e["questions"]]
        self.assertEqual(len(questions),77)
        self.assertEqual(len({q["id"] for q in questions}),77)
        manifest=json.loads((DRAFT/"course.json").read_text(encoding="utf-8"))
        import re
        slugs=set()
        quiz_ids=set()
        for name in manifest["files"]:
            if not name.startswith("chapters/"): continue
            content=(DRAFT/name).read_text(encoding="utf-8")
            slugs.update(re.findall(r'^@@@ lesson\nslug: "([^"]+)"',content,re.M))
            for lesson in content.split("@@@ lesson\n")[1:]:
                fa,en=lesson.split("@@@ en\n",1)
                ids=lambda s:re.findall(r'(?m)^```quiz\nid: "([^"]+)"',s)
                self.assertEqual(ids(fa),ids(en))
                for qid in ids(fa):
                    self.assertNotIn(qid,quiz_ids)
                    quiz_ids.add(qid)
        self.assertEqual(len(slugs),93)
        self.assertEqual(len(quiz_ids),332)
        for q in questions:
            self.assertIn(q["lesson"],slugs)
            self.assertTrue(q["prompt"]["fa"] and q["prompt"]["en"])
            self.assertTrue(q["solution"]["fa"] and q["solution"]["en"])
            self.assertEqual(q["points"],4 if q["answer"] is None else 2)
        for lang in ("fa","en"):
            prompts = (DRAFT / f"assessments/QUESTIONS.{lang}.md").read_text(encoding="utf-8")
            answers = (DRAFT / f"assessments/ANSWERS.{lang}.md").read_text(encoding="utf-8")
            for exam in data["exams"]:
                for index, question in enumerate(exam["questions"], 1):
                    with self.subTest(locale=lang, question=question["id"]):
                        self.assertIn(f"{index}. {question['prompt'][lang]} ({question['points']})\n", prompts)
                        key = f"{index}. **{question['solution'][lang]}** · `{question['lesson']}`"
                        if question["answer"] is not None:
                            label = {"en": "Result", "fa": "نتیجه"}[lang]
                            key += f" · {label} `{question['answer']:.8g}`"
                        self.assertIn(key, answers.splitlines())
            self.assertTrue((DRAFT/f"review/FORMULAS.{lang}.md").is_file())
        z=NormalDist().inv_cdf(.95)
        self.assertAlmostEqual(1-NormalDist().cdf(z-3),.912315,places=6)

    def test_applied_inference_supplement(self):
        import runpy
        from fractions import Fraction as F
        from math import exp, erfc, sqrt
        lab=runpy.run_path(str(DRAFT/"labs"/"applied_inference.py"))
        g=lab["chi_square"]([18,22,20],[20,20,20])
        self.assertEqual(g,F(2,5))
        self.assertAlmostEqual(exp(-float(g)/2),.818730753)
        self.assertEqual(lab["chi_square"]([25,35],[30,30]),F(5,3))
        x,e=lab["independence"]([[30,10],[20,40]])
        self.assertEqual(e,[20,20,30,30])
        self.assertEqual(x,F(50,3))
        self.assertAlmostEqual(sqrt(float(x)/100),.40824829046)
        self.assertAlmostEqual(erfc(sqrt(float(x)/2)),.0000446,places=7)
        b,w,f=lab["anova"]([[2,3,4],[4,5,6],[6,7,8]])
        self.assertEqual((b,w,f),(24,6,12))
        self.assertAlmostEqual((1+float(f)/3)**-3,.008)
        self.assertEqual(b/(b+w),F(4,5))
        self.assertEqual(lab["rank_exact_no_ties"](3,3,0),F(1,10))
        beta,resid,sse=lab["orthogonal_regression"]()
        self.assertEqual(beta,[10,2,3])
        self.assertEqual(resid,[1,-1,-1,1])
        self.assertEqual(sse,4)
        n,power=lab["planning"]()
        self.assertEqual(n,63)
        self.assertGreaterEqual(power,.8)
        self.assertEqual(lab["chi_square"]([15,25,20],[20,20,20]),F(5,2))
        self.assertEqual(lab["anova"]([[4,6,8],[8,10,12],[12,14,16]])[2],12)

    def test_probability_models_supplement(self):
        import runpy
        from fractions import Fraction as F
        from math import exp, log, factorial
        lab=runpy.run_path(str(DRAFT/"labs"/"probability_models.py"))
        self.assertEqual(lab["geometric"](3,F(1,4)),F(9,64))
        self.assertEqual(lab["hypergeom"](10,4,3,2),F(3,10))
        self.assertEqual(sum(lab["hypergeom"](10,4,3,k) for k in range(4)),1)
        self.assertEqual(lab["hypergeom"](8,3,2,2),F(3,28))
        self.assertAlmostEqual(exp(-1),.367879,places=6)
        self.assertEqual(F(3,4),F(3,2**2))
        self.assertEqual(lab["beta_update"](2,3,10,7),(9,6,F(3,5),F(3,200)))
        self.assertEqual(lab["beta_update"](3,2,5,2)[2],F(1,2))
        self.assertEqual(F(factorial(14),factorial(8)*factorial(5)),18018)
        for x,expected in enumerate([.25,.5,.75]):
            self.assertAlmostEqual(lab["logistic"]((x-1)*log(3)),expected)
        self.assertAlmostEqual(-log(lab["logistic"](0)),.693147,places=6)
        self.assertEqual(lab["factorial_example"](),(18,32,8,8,(9,16,4)))

    def test_longitudinal_missing_supplement(self):
        import runpy
        from fractions import Fraction as F
        from math import sqrt
        lab=runpy.run_path(str(DRAFT/"labs"/"longitudinal_missing.py"))
        m,se=lab["paired_change"]([10,15,8,12],[13,19,11,16])
        self.assertEqual(m,3.5)
        self.assertAlmostEqual(se,sqrt(1/12))
        self.assertEqual(lab["icc"](4,6),F(2,5))
        self.assertEqual(lab["icc"](5,15),F(1,4))
        self.assertEqual(lab["random_intercept_prediction"](2,4,6,3),F(12,7))
        self.assertEqual(lab["bounded_mean"]([2,4,None,6,None],0,10),(F(12,5),F(32,5)))
        self.assertEqual(lab["bounded_mean"]([3,None,7,None],0,10)[0],F(5,2))
        self.assertEqual(lab["rubin"]([4,5,6],[F(1,4)]*3),(5,F(1,4),1,F(19,12)))
        self.assertEqual(lab["rubin"]([5,5,5],[F(1,4)]*3)[-1],F(1,4))
        self.assertEqual(lab["rubin"]([1,3,5],[1]*3)[2],4)
        self.assertEqual((12-1)*(3-1),22)
        with self.assertRaises(ValueError): lab["icc"](0,0)
        with self.assertRaises(ValueError): lab["rubin"]([1],[1])
        with self.assertRaises(ValueError): lab["bounded_mean"]([11,None],0,10)
