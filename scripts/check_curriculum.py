"""Validate planning metadata without importing or modifying courses."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CUR = ROOT / "curriculum"

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def validate(root=ROOT):
    cur = root / "curriculum"
    errors = []
    domains = load(cur / "domains.json")["domains"]
    rows = load(cur / "course-catalog.json")["courses"]
    domain_ids = [x["id"] for x in domains]
    slugs = [x["slug"] for x in rows]
    if len(set(domain_ids)) != len(domain_ids):
        errors.append("duplicate domain")
    if len(set(slugs)) != len(slugs):
        errors.append("duplicate course slug")
    by_slug = {x["slug"]: x for x in rows}
    def bilingual(t):
        return isinstance(t, dict) and all(isinstance(t.get(k), str) and t[k].strip() for k in ("fa", "en"))
    for d in domains:
        if not bilingual(d.get("title")):
            errors.append(f"{d['id']}: missing bilingual domain title")
    for x in rows:
        s = x["slug"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", s):
            errors.append(f"{s}: invalid slug")
        if x["domain"] not in domain_ids or not bilingual(x.get("title")):
            errors.append(f"{s}: invalid domain or bilingual title")
        status = x["status"]
        if status not in {"planned", "authored"}:
            errors.append(f"{s}: invalid status")
            continue
        expected = f"courses/{s}" if status == "authored" else f"curriculum/planned-courses/{s}"
        if x["path"] != expected:
            errors.append(f"{s}: inconsistent path")
        try:
            if status == "authored":
                meta = load(root / expected / "course.json")
                if meta["slug"] != s or not any(f.startswith("chapters/") for f in meta["files"]):
                    errors.append(f"{s}: authored course lacks matching metadata or chapter")
            else:
                plan = load(root / expected / "course-plan.json")
                if (plan["slug"], plan["domain"], plan["requires"], plan["title"], plan["status"]) != (s, x["domain"], x["requires"], x["title"], status):
                    errors.append(f"{s}: plan and catalog differ")
                ch = plan["chapters"]
                if not ch or [c["position"] for c in ch] != list(range(1, len(ch) + 1)) or not all(bilingual(c.get("title")) for c in ch):
                    errors.append(f"{s}: invalid chapter outline")
                if (root / "courses" / s).exists():
                    errors.append(f"{s}: planned course is inside publication boundary")
        except (OSError, ValueError, KeyError) as e:
            errors.append(f"{s}: {e}")
        req = x["requires"]
        if len(set(req)) != len(req) or any(r not in by_slug or r == s for r in req):
            errors.append(f"{s}: invalid prerequisite")
    actual = {p.name for p in (root / "courses").iterdir() if p.is_dir()}
    if actual != {x["slug"] for x in rows if x["status"] == "authored"}:
        errors.append("catalog does not match authored course folders")
    active, done = set(), set()
    def visit(s):
        if s in active:
            errors.append(f"prerequisite cycle: {s}")
            return
        if s in done or s not in by_slug:
            return
        active.add(s)
        for r in by_slug[s]["requires"]:
            visit(r)
        active.remove(s)
        done.add(s)
    for s in slugs:
        visit(s)
    for p in sorted((cur / "learning-paths").glob("*.json")):
        path = load(p)
        if path["id"] != p.stem or not bilingual(path.get("title")):
            errors.append(f"{p.name}: invalid path identity or title")
        seen = set()
        for s in path["sequence"]:
            if s not in by_slug or s in seen:
                errors.append(f"{p.name}: unknown or repeated course {s}")
                continue
            missing = set(by_slug[s]["requires"]) - seen
            if missing:
                errors.append(f"{p.name}: {s} needs {sorted(missing)} first")
            seen.add(s)
    return errors

if __name__ == "__main__":
    errors = validate()
    for e in errors:
        print("ERROR:", e)
    print(f"Curriculum: {len(errors)} errors")
    sys.exit(bool(errors))
