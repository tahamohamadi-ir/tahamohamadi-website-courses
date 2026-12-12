#!/usr/bin/env python3
"""Roadmap tools for this repository (contract: ROADMAP-V1, see AUTHORING-ROADMAPS.md).

  python scripts/roadmapkit.py check [slug]      validate roadmaps/*.yaml (or one)
  python scripts/roadmapkit.py suggest <slug>    print lessons that may fit each node
  python scripts/roadmapkit.py json <slug>       print the normalised document
  python scripts/roadmapkit.py lessons <course>  list chapter and lesson slugs with English titles

Links must point at courses in curriculum/course-catalog.json and at chapters or
lessons that exist in courses/<course>/. A link to a planned course is a warning.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lmdkit  # noqa: E402
from roadmap_doc import check_links, parse, roadmap_cycles  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
ROADMAPS = ROOT / "roadmaps"

STOP = {
    "a", "an", "and", "the", "of", "to", "in", "for", "with", "on", "by", "from",
    "into", "how", "what", "why", "using", "basics", "introduction", "intro", "part",
}


class Catalog:
    """Courses, chapters and lessons as written in this repository."""

    def __init__(self, root: Path = ROOT):
        self.root = root
        data = json.loads((root / "curriculum" / "course-catalog.json").read_text(encoding="utf-8"))
        self.status = {c["slug"]: c["status"] for c in data["courses"]}
        self.chapters: dict[str, set[str]] = {}
        self.lessons: dict[str, dict[str, dict]] = {}
        for course_dir in sorted((root / "courses").glob("*/")):
            meta_path = course_dir / "course.json"
            if not meta_path.exists():
                continue
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
            slug = meta["slug"]
            self.status.setdefault(slug, "authored")
            chapters: set[str] = set()
            lessons: dict[str, dict] = {}
            for rel in meta.get("files", []):
                path = course_dir / rel
                if not rel.startswith("chapters/") or not path.exists():
                    continue
                rep = lmdkit.Report()
                current = None
                for block in lmdkit.parse(path, rep):
                    if block.kind == "chapter" and block.data.get("slug"):
                        chapters.add(str(block.data["slug"]))
                        current = None
                    elif block.kind == "lesson" and block.data.get("slug"):
                        current = str(block.data["slug"])
                        lessons[current] = {
                            "chapter": str(block.data.get("chapter", "")),
                            "concepts": [str(c) for c in block.data.get("concepts") or []],
                            "title": "",
                        }
                    elif block.kind == "en" and current and current in lessons:
                        lessons[current]["title"] = str(block.data.get("title", ""))
                        current = None
            self.chapters[slug] = chapters
            self.lessons[slug] = lessons

    def lookup(self, roadmaps: set[str]):
        def find(kind: str, ref: str) -> str:
            if kind == "roadmap":
                return "ok" if ref in roadmaps else "unknown"
            course = ref.split("/", 1)[0]
            state = self.status.get(course)
            if state is None:
                return "unknown"
            if state == "planned" and course not in self.lessons:
                return "planned" if kind == "course" else "unknown"
            if kind == "course":
                return "ok"
            item = ref.split("/", 1)[1]
            pool = self.chapters if kind == "chapter" else self.lessons
            return "ok" if item in pool.get(course, {}) else "unknown"

        return find


def load_all(only: str | None = None):
    results = {}
    for path in sorted(ROADMAPS.glob("*.yaml")):
        slug = path.stem
        if only and slug != only:
            continue
        results[slug] = parse(path.read_text(encoding="utf-8"), slug)
    return results


def domains() -> set[str]:
    data = json.loads((ROOT / "curriculum" / "domains.json").read_text(encoding="utf-8"))
    return {d["id"] for d in data["domains"]}


def check(only: str | None = None) -> int:
    results = load_all(only)
    if only and only not in results:
        print(f"ERROR: roadmaps/{only}.yaml does not exist")
        return 1
    catalog = Catalog()
    known_domains = domains()
    all_slugs = {p.stem for p in ROADMAPS.glob("*.yaml")}
    errors = warnings = 0
    docs = {}
    for slug, (doc, errs, warns) in results.items():
        if doc is not None:
            docs[slug] = doc
            if doc["domain"] not in known_domains:
                errs = errs + [{"code": "RM_FIELD", "path": "domain", "message": f"domain {doc['domain']!r} is not in curriculum/domains.json"}]
            for issue in check_links(doc, catalog.lookup(all_slugs)):
                (errs if issue["code"] == "RM_LINK_UNKNOWN" else warns).append(issue)
        for e in errs:
            print(f"ERROR roadmaps/{slug}.yaml {e['path']}: {e['code']} {e['message']}")
        for w in warns:
            print(f"warning roadmaps/{slug}.yaml {w['path']}: {w['code']} {w['message']}")
        errors += len(errs)
        warnings += len(warns)
    if not only:
        cycle = roadmap_cycles(docs)
        if cycle:
            print("ERROR: RM_ROADMAP_CYCLE roadmaps link in a cycle: " + " -> ".join(cycle))
            errors += 1
    print(f"Roadmaps: {len(results)} checked, {errors} errors, {warnings} warnings")
    return 1 if errors else 0


def words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower().replace("-", " ")) if len(w) > 2 and w not in STOP}


def suggest(slug: str) -> int:
    doc, errs, _ = load_all(slug).get(slug, (None, [{"message": "not found"}], []))
    if doc is None:
        print(f"ERROR: roadmaps/{slug}.yaml is not valid; run check first")
        return 1
    catalog = Catalog()
    for stage in doc["stages"]:
        for node in stage["nodes"]:
            want = words(node.get("en", {}).get("label", "")) | words(node["id"])
            linked = {link["ref"] for link in node["links"]}
            scored = []
            for course, lessons in catalog.lessons.items():
                for lesson, info in lessons.items():
                    ref = f"{course}/{lesson}"
                    if ref in linked:
                        continue
                    have = words(info["title"]) | words(lesson) | set().union(*(words(c) for c in info["concepts"])) if info["concepts"] else words(info["title"]) | words(lesson)
                    score = len(want & have)
                    if score:
                        scored.append((score, ref, info["title"]))
            scored.sort(key=lambda x: (-x[0], x[1]))
            print(f"[{stage['id']}] {node['id']}: {node.get('en', {}).get('label', '')}")
            for score, ref, title in scored[:5]:
                print(f"    - lesson: {ref}    # {title} (match {score})")
    return 0


def lessons(course: str) -> int:
    catalog = Catalog()
    if course not in catalog.lessons:
        print(f"ERROR: courses/{course} does not exist")
        return 1
    by_chapter: dict[str, list[tuple[str, str]]] = {}
    for slug, info in catalog.lessons[course].items():
        by_chapter.setdefault(info["chapter"], []).append((slug, info["title"]))
    for chapter in sorted(by_chapter):
        print(f"chapter: {course}/{chapter}")
        for slug, title in by_chapter[chapter]:
            print(f"    lesson: {course}/{slug}    # {title}")
    return 0


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if not argv or argv[0] not in ("check", "suggest", "json", "lessons"):
        print(__doc__)
        return 2
    cmd, rest = argv[0], argv[1:]
    if cmd == "check":
        return check(rest[0] if rest else None)
    if not rest:
        print(__doc__)
        return 2
    if cmd == "suggest":
        return suggest(rest[0])
    if cmd == "lessons":
        return lessons(rest[0])
    doc, errs, _ = load_all(rest[0]).get(rest[0], (None, [], []))
    if doc is None:
        for e in errs:
            print(f"ERROR {e['path']}: {e['code']} {e['message']}")
        return 1
    print(json.dumps(doc, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
