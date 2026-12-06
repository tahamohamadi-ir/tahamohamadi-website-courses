"""Regression checks for the authored discrete mathematics chapters."""
import json,re,runpy,unittest
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
C=ROOT/"courses/discrete-mathematics"
class DiscreteDraftTests(unittest.TestCase):
    def test_inventory_and_answers(self):
        manifest=json.loads((C/"course.json").read_text(encoding="utf-8"))
        plan=json.loads((C/"curriculum.json").read_text(encoding="utf-8"))
        chapters=[p for p in manifest["files"] if p.startswith("chapters/")]
        authored=[l["slug"] for c in plan["chapters"] for l in c["lessons"] if l["status"]=="authored"]
        texts=[(C/p).read_text(encoding="utf-8") for p in chapters]
        found=[s for text in texts for s in re.findall(r'^@@@ lesson\nslug: "([^"]+)"',text,re.M)]
        self.assertEqual(found,authored)
        self.assertEqual(len(found),20)
        keys={}
        for text in texts:
            for lesson in text.split("@@@ lesson\n")[1:]:
                fa,en=lesson.split("@@@ fa\n",1)[1].split("@@@ en\n",1)
                for block in re.findall(r"\x60\x60\x60quiz\n([\s\S]*?)\n\x60\x60\x60",fa):
                    v=yaml.safe_load(block);keys[v["id"]]=v["answer"]
                self.assertEqual(fa.count("\x60\x60\x60quiz\n"),4)
                self.assertEqual(en.count("\x60\x60\x60quiz\n"),4)
                self.assertEqual(fa.count("\x60\x60\x60widget formula\n"),1)
                self.assertEqual(en.count("\x60\x60\x60widget formula\n"),1)
        self.assertEqual(len(keys),80)
        self.assertEqual(keys["ch1-l06-q3"],2*1*3+1+3)
        self.assertEqual(keys["ch1-l02-q1"],2**4)
        self.assertEqual(keys["ch1-l07-q2"],(-5)*(-4))
        self.assertEqual(keys['ch2-l01-q3'],2**3-1)
        self.assertEqual(keys['ch2-l02-q3'],8+6-2*3)
        self.assertEqual(keys['ch2-l03-q3'],2*3*4)
        self.assertEqual(keys['ch2-l04-q3'],len({n for n in range(-2,3) if n*n in {0,4}}))
        self.assertEqual(keys['ch2-l06-q3'],-3+7)
        self.assertEqual(keys['ch2-l07-q3'],2*4)
        self.assertEqual(keys['ch3-l01-q3'],sum(4*i-1 for i in range(1,6)))
        self.assertEqual(keys['ch3-l02-q3'],(15-3)//4)
        self.assertEqual(keys['ch3-l03-q3'],40//8)
        self.assertEqual(keys['ch3-l04-q3'],4+5*6)
        self.assertEqual(keys['ch3-l05-q3'],7+6)
        self.assertEqual(keys['ch3-l06-q3'],len(range(7)))
    def test_induction_lab(self):
        runpy.run_path(str(C/'labs/induction_recursion_lab.py'),run_name='__main__')
    def test_sets_lab(self):
        runpy.run_path(str(C/'labs/sets_functions_lab.py'),run_name='__main__')
    def test_logic_lab(self):
        runpy.run_path(str(C/"labs/logic_lab.py"),run_name="__main__")
