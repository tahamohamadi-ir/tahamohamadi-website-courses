"""Guard reviewed calculus answer keys and bilingual quiz identity."""
import json,re,unittest,math
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
COURSE=ROOT/"courses/calculus"
class CalculusQuizReferenceTests(unittest.TestCase):
    def test_reference_answers_and_locale_identity(self):
        ref=json.loads((COURSE/"review/QUIZ-REFERENCE-ANSWERS.json").read_text(encoding="utf-8"))["answers"]
        course=json.loads((COURSE/"course.json").read_text(encoding="utf-8"))
        seen={}
        for path in course["files"]:
            if not path.startswith("chapters/"): continue
            text=(COURSE/path).read_text(encoding="utf-8")
            for lesson in text.split("@@@ lesson\n")[1:]:
                fa,en=lesson.split("@@@ fa\n",1)[1].split("@@@ en\n",1)
                def quizzes(body):
                    return [yaml.safe_load(s) for s in re.findall(r"```quiz\n([\s\S]*?)\n```",body)]
                fq,eq=quizzes(fa),quizzes(en)
                self.assertEqual([x["id"] for x in fq],[x["id"] for x in eq])
                for q,e in zip(fq,eq):
                    i=q["id"]
                    with self.subTest(id=i):
                        self.assertNotIn(i,seen)
                        self.assertIn(i,ref)
                        a,b=q["answer"],ref[i]
                        if isinstance(b,bool) or isinstance(b,list) or q["type"]=="mcq":
                            self.assertEqual(type(a),type(b))
                            self.assertEqual(a,b)
                        else:
                            self.assertTrue(math.isclose(a,b,abs_tol=1e-6,rel_tol=0),f"{a} != {b}")
                        self.assertTrue(q.get("prompt") and e.get("prompt"))
                        self.assertTrue(q.get("explain") and e.get("explain"))
                        if q["type"]=="mcq":
                            self.assertEqual(len(q["choices"]),len(e["choices"]))
                            self.assertTrue(0<=a<len(q["choices"]))
                        seen[i]=a
        self.assertEqual(set(seen),set(ref))
        self.assertEqual(len(seen),300)

if __name__=="__main__":
    unittest.main()
