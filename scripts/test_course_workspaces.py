"""Guard planning scaffolds against drift and accidental publication."""
import json
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CUR=ROOT/"curriculum"
def load(path): return json.loads(path.read_text(encoding="utf-8"))

class CourseWorkspaceTests(unittest.TestCase):
    def test_future_course_workspaces(self):
        catalog=load(CUR/"course-catalog.json")["courses"]
        for course in catalog:
            slug=course["slug"]
            if course["status"]!="planned" or slug=="statistics-and-probability":
                continue
            with self.subTest(course=slug):
                plan_root=ROOT/course["path"]
                draft=CUR/"drafts"/slug
                self.assertFalse((ROOT/"courses"/slug).exists())
                for folder in ("chapters","labs","assessments","review","resources"):
                    self.assertTrue((draft/folder/"README.md").is_file())
                self.assertTrue((draft/"README.md").is_file())
                plan=load(plan_root/"course-plan.json")
                expected={str(c["position"]).zfill(2):c for c in plan["chapters"]}
                actual={v.parent.name:v for v in (plan_root/"chapters").glob("*/chapter-plan.json")}
                self.assertEqual(set(actual),set(expected))
                for pos,source in expected.items():
                    spec=load(actual[pos])
                    self.assertEqual((spec["course"],spec["position"],spec["title"]),(slug,source["position"],source["title"]))
                    self.assertTrue((actual[pos].parent/"lessons"/"README.md").is_file())
