"""Guard the public versioned resource links and canonical written paper."""
import json,re,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
C=ROOT/"courses/calculus"
PIN="4c23c3b568ddf704e25ec1013d55c0bbd4f02bcf"
class CalculusReleaseResourcesTests(unittest.TestCase):
    def test_resources(self):
        manifest=json.loads((C/"course.json").read_text(encoding="utf-8"))
        chapters=[x for x in manifest["files"] if x.startswith("chapters/")]
        labs=["limits_lab.py","derivatives_lab.py","integration_lab.py","series_lab.py","multivariable_lab.py","optimization_lab.py","applications_lab.py","curves_lab.py","ode_lab.py","vector_calculus_lab.py","cumulative_lab.py"]
        for i,path in enumerate(chapters,1):
            last=(C/path).read_text(encoding="utf-8").split("@@@ lesson\n")[-1]
            fa,en=last.split("@@@ en\n")
            for lang,body in (("fa",fa),("en",en)):
                for kind in ("QUESTIONS","ANSWERS"):
                    p=f"assessments/CH{i:02d}-{kind}.{lang}.md"
                    self.assertTrue((C/p).is_file())
                    self.assertIn(f"/blob/{PIN}/courses/calculus/{p}",body)
                p="labs/"+labs[i-1]
                self.assertTrue((C/p).is_file())
                self.assertIn(f"/blob/{PIN}/courses/calculus/{p}",body)
    def test_written_exam_mirror(self):
        lesson=next(s for s in (C/"chapters/11-cumulative-review.lmd").read_text(encoding="utf-8").split("@@@ lesson\n") if s.startswith('slug: "calculus-cumulative-exam"'))
        fa,en=lesson.split("@@@ en\n")
        for lang,body,heading in (("fa",fa,"## خودسنجی کوتاه پس از آزمون"),("en",en,"## Post-exam mini-check")):
            canonical=(C/f"assessments/CH11-QUESTIONS.{lang}.md").read_text(encoding="utf-8")
            paper=re.findall(r"^\d+\. .+$",canonical,re.M)
            self.assertEqual(len(paper),20)
            self.assertEqual(re.findall(r"^\d+\. .+$",body.split(heading)[0],re.M),paper)
            self.assertEqual(body.count("```quiz\n"),4)
            self.assertIn(f"CH11-ANSWERS.{lang}.md",body.split(heading)[1])
