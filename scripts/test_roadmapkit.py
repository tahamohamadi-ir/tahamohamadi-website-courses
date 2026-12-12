"""Tests for roadmap_doc.py and roadmapkit.py (ROADMAP-V1)."""

import json
import tempfile
import unittest
from pathlib import Path

import roadmapkit
from roadmap_doc import check_links, detect_cycle, parse, roadmap_cycles

FIX = Path(__file__).resolve().parent / "fixtures" / "roadmap-v1"
ROOT = Path(__file__).resolve().parents[1]


class FixtureTests(unittest.TestCase):
    def test_every_fixture_gives_its_codes(self):
        expected = json.loads((FIX / "expected.json").read_text(encoding="utf-8"))
        for name, codes in expected.items():
            with self.subTest(name=name):
                doc, errors, _ = parse((FIX / name).read_text(encoding="utf-8"), name[:-5])
                self.assertEqual(sorted({e["code"] for e in errors}), sorted(codes))
                self.assertEqual(doc is None, bool(codes))

    def test_normalised_defaults(self):
        doc, _, _ = parse((FIX / "valid-minimal.yaml").read_text(encoding="utf-8"))
        node = doc["stages"][0]["nodes"][0]
        self.assertEqual(node["importance"], "core")
        self.assertEqual(node["requires"], [])
        self.assertEqual(node["links"], [{"kind": "course", "ref": "calculus"}])
        self.assertEqual(doc["locales"], ["fa", "en"])
        self.assertEqual(doc["position"], 100)

    def test_slug_must_match_file_name(self):
        _, errors, _ = parse((FIX / "valid-minimal.yaml").read_text(encoding="utf-8"), "other")
        self.assertEqual([e["code"] for e in errors], ["RM_FIELD"])

    def test_persian_only_roadmap_needs_no_english(self):
        text = (FIX / "valid-minimal.yaml").read_text(encoding="utf-8")
        text = text.replace("en:\n  title: Sample roadmap\n  summary: A short summary\n", "locales: [fa]\n")
        text = text.replace("    en: { title: One }\n", "").replace("        en: { label: Node }\n", "")
        doc, errors, _ = parse(text)
        self.assertEqual(errors, [])
        self.assertEqual(doc["locales"], ["fa"])

    def test_empty_node_is_a_warning(self):
        text = (FIX / "valid-minimal.yaml").read_text(encoding="utf-8").replace("        links:\n          - course: calculus\n", "")
        doc, errors, warnings = parse(text)
        self.assertEqual(errors, [])
        self.assertEqual([w["code"] for w in warnings], ["RM_EMPTY_NODE"])


class LinkTests(unittest.TestCase):
    def test_check_links_reports_unknown_and_planned(self):
        doc, _, _ = parse((FIX / "valid-full.yaml").read_text(encoding="utf-8"))
        states = {"roadmap": "ok", "chapter": "planned", "lesson": "unknown"}
        codes = [i["code"] for i in check_links(doc, lambda kind, ref: states[kind])]
        self.assertEqual(codes, ["RM_LINK_PLANNED", "RM_LINK_UNKNOWN"])

    def test_roadmap_cycle_across_files(self):
        a = {"stages": [{"nodes": [{"links": [{"kind": "roadmap", "ref": "b"}]}]}]}
        b = {"stages": [{"nodes": [{"links": [{"kind": "roadmap", "ref": "a"}]}]}]}
        self.assertEqual(roadmap_cycles({"a": a, "b": b}), ["a", "b", "a"])
        self.assertIsNone(detect_cycle({"a": ["b"], "b": []}))


class RepositoryTests(unittest.TestCase):
    def test_catalog_reads_real_courses(self):
        catalog = roadmapkit.Catalog(ROOT)
        self.assertIn("calculus", catalog.lessons)
        self.assertTrue(catalog.lessons["calculus"])
        find = catalog.lookup(set())
        lesson = next(iter(catalog.lessons["calculus"]))
        self.assertEqual(find("lesson", f"calculus/{lesson}"), "ok")
        self.assertEqual(find("lesson", "calculus/no-such-lesson"), "unknown")
        self.assertEqual(find("course", "deep-learning"), "planned")
        self.assertEqual(find("course", "no-such-course"), "unknown")

    def test_repository_roadmaps_pass(self):
        self.assertEqual(roadmapkit.check(), 0)


if __name__ == "__main__":
    unittest.main()
