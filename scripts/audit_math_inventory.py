"""Regenerate the math inventory from manifests, without changing course content."""
import csv
import json
import re
from pathlib import Path
from graphlib import TopologicalSorter

from collections import Counter, defaultdict
from quality_audit import audit_path
from roadmapkit import load_all
from lmdkit import Report, parse

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/mathematics-for-ai"
COURSES = """mathematical-prerequisites discrete-mathematics elementary-linear-algebra
calculus statistics-and-probability mathematical-optimization numerical-methods information-theory""".split()


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def inventory(course, links):
    flags = defaultdict(Counter)
    folder = ROOT / "courses" / course
    audit = audit_path(folder)
    for finding in audit.findings:
        flags[finding.lesson][finding.locale + ":" + finding.code] += 1
    draft = ROOT / "curriculum/drafts" / course
    files = [f for f in read(folder / "course.json")["files"] if f.startswith("chapters/")]
    if sorted(files) != sorted(p.relative_to(folder).as_posix() for p in folder.glob("chapters/*.lmd")):
        raise ValueError(f"Manifest mismatch: {course}")
    rows, graph, positions = [], {}, set()
    for file in files:
        path = folder / file
        report = Report()
        blocks = parse(path, report)
        if report.errors:
            raise ValueError(report.errors)
        chapter = next(b.data for b in blocks if b.kind == "chapter")
        positions.add(chapter["position"])
        for i, block in enumerate(blocks):
            if block.kind != "lesson":
                continue
            data = block.data
            slug = data["slug"]
            if slug in graph:
                raise ValueError(f"Duplicate: {course}/{slug}")
            deps = data.get("requires", [])
            row = dict(course=course, chapter=chapter["position"], slug=slug,
                       file=path.relative_to(ROOT).as_posix(), line=block.line,
                       requires=" ".join(deps), pending_refs=" ".join(d for d in deps if d not in graph),
                       concepts=" ".join(data.get("concepts", [])),
                       source=data.get("source_ref", ""), minutes=data.get("minutes", ""))
            keys = [("course", course), ("chapter", course + "/" + chapter["slug"]),
                    ("lesson", course + "/" + slug)]
            row["roadmap"] = " ".join(sorted({n for key in keys for n in links[key]}))
            row["alerts"] = sum(flags[slug].values())
            row["review_signals"] = " ".join(f"{k}={v}" for k, v in sorted(flags[slug].items()))
            graph[slug] = deps
            for locale in blocks[i+1:i+3]:
                lang = locale.kind
                body = "\n".join(locale.body)
                row[lang] = locale.data["title"]
                row[lang+"_chars"] = len(body.strip())
                for name, pattern in dict(quiz=r"^```quiz\b", widget=r"^```widget\b",
                                          example=r"^:{3,}example\b", solution=r"^:{3,}solution\b").items():
                    row[lang+"_"+name] = len(re.findall(pattern, body, re.M))
            rows.append(row)
    if audit.lessons_checked != len(rows) or sum(r["alerts"] for r in rows) != len(audit.findings):
        raise ValueError(f"Audit mismatch: {course}")
    print(audit.counts())
    list(TopologicalSorter(graph).static_order())
    plan = ROOT / "curriculum/planned-courses" / course / "course-plan.json"
    planned = read(plan)["chapters"] if plan.exists() else []
    missing = [c["title"]["fa"] for c in planned if c["position"] not in positions]
    drafts = list(draft.glob("chapters/*.lmd"))
    identical = sum((folder / "chapters" / p.name).exists() and
                    (folder / "chapters" / p.name).read_bytes() == p.read_bytes() for p in drafts)
    print(course, len(files), len(rows), "drafts/equal", len(drafts), identical, "unmatched", missing)
    return rows


if __name__ == "__main__":
    doc, errors, _ = load_all("mathematics-for-ai")["mathematics-for-ai"]
    if errors:
        raise ValueError(errors)
    links = defaultdict(set)
    for stage in doc["stages"]:
        for node in stage["nodes"]:
            for link in node["links"]:
                links[link["kind"], link["ref"]].add(node["id"])
    results = [row for course in COURSES for row in inventory(course, links)]
    covered = {(r["course"], r["slug"]) for r in results if r["roadmap"]}
    for row in results:
        row["outside_path"] = " ".join(
            dep for dep in row["requires"].split()
            if row["roadmap"] and (row["course"], dep) not in covered
        )
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "lessons.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=results[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)
