"""Guard the additive track and native lab pilot."""
import json
from pathlib import Path
import runpy
import unittest

ROOT=Path(__file__).resolve().parents[1]
def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

class MathArchitectureTests(unittest.TestCase):
    def test_track_registry(self):
        track=load("curriculum/tracks/mathematics-for-ai/track.json")
        path=load(track["learning_path"])
        courses={x["slug"]:x for x in load("curriculum/course-catalog.json")["courses"]}
        self.assertEqual(track["id"],path["id"])
        for module in track["cross_course_modules"]:
            self.assertIn(module["owner"],path["sequence"])
            self.assertTrue(all(x in courses for x in module["related"]))
        for slug in ("mathematical-prerequisites","numerical-methods","information-theory","stochastic-processes"):
            self.assertIn(slug,path["sequence"])
            self.assertEqual(courses[slug]["domain"],"math")
    def test_labs_and_reference_results(self):
        courses={x["slug"] for x in load("curriculum/course-catalog.json")["courses"]}
        labs=load("laboratories/catalog.json")["labs"]
        self.assertEqual(len({x["id"] for x in labs}),len(labs))
        for lab in labs:
            self.assertIn(lab["course"],courses)
            self.assertGreater(lab["timeoutMs"],0)
            self.assertGreater(lab["maxOutputBytes"],0)
            for field in ("source","fallback"):
                p=(ROOT/lab[field]).resolve()
                self.assertTrue(p.is_relative_to(ROOT/"laboratories"))
                self.assertTrue(p.is_file())
        pilot=labs[0]
        fit=runpy.run_path(str(ROOT/pilot["source"]))["fit"]
        self.assertEqual(fit([0,1,2],[1,3,5]),pilot["expected"])
        self.assertEqual(fit([0,1,2],[0,2,4])["slope"],2)
        with self.assertRaises(ValueError):
            fit([1,1],[1,2])
