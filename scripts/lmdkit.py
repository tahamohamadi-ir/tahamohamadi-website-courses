#!/usr/bin/env python3
"""Check and build LMD Bundle v2 course files.

    python scripts/lmdkit.py check                    # every course
    python scripts/lmdkit.py check courses/<course>   # one course
    python scripts/lmdkit.py build <course>           # dist/<course>.bundle.lmd
    python scripts/lmdkit.py outline <course>         # chapters, lessons, requires

This is a fast local check. The website's importer (`manage.py lmd_bundle_check`)
is the final authority: it also validates every LMD body and fence in full.
Needs Python 3.10+ and PyYAML (`pip install pyyaml`).
"""

from __future__ import annotations

import json
import math
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
COURSES = ROOT / "courses"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
HEADER = re.compile(r"^@@@ ([a-z]+)\s*$")
FENCE = re.compile(r"^(`{3,}|~{3,})\s*([a-z]+)?(?:\s+([a-z0-9-]+))?")
KINDS = {"lesson", "review", "exam", "lab"}
ID_FENCES = {"quiz", "cards", "widget", "chart", "diagram", "derive", "conceptmap", "pylab"}


@dataclass
class Block:
    kind: str
    line: int
    data: dict
    body: list[str] = field(default_factory=list)
    body_line: int = 0


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def err(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"{where}: {msg}")


def parse(path: Path, rep: Report) -> list[Block]:
    """Split a file into header blocks; a locale block keeps the body under it."""
    lines = path.read_text(encoding="utf-8").splitlines()
    blocks: list[Block] = []
    i, fence = 0, None
    while i < len(lines):
        line = lines[i]
        m = FENCE.match(line)
        if m and blocks and fence is None:
            fence = m.group(1)[0]
        elif fence and line.strip().startswith(fence * 3):
            fence = None
        hm = HEADER.match(line) if fence is None else None
        if not hm:
            if blocks and blocks[-1].kind in ("fa", "en"):
                blocks[-1].body.append(line)
            elif line.strip():
                rep.err(f"{path.name}:{i + 1}", "text outside a header or lesson body")
            i += 1
            continue
        start = i
        i += 1
        raw = []
        while i < len(lines) and lines[i] != "@@@":
            raw.append(lines[i])
            i += 1
        if i >= len(lines):
            rep.err(f"{path.name}:{start + 1}", f"'@@@ {hm.group(1)}' header is never closed")
            break
        try:
            data = yaml.safe_load("\n".join(raw)) or {}
        except yaml.YAMLError as exc:
            rep.err(f"{path.name}:{start + 1}", f"YAML error: {exc}".splitlines()[0])
            data = {}
        if not isinstance(data, dict):
            rep.err(f"{path.name}:{start + 1}", "header must be a YAML mapping")
            data = {}
        blocks.append(Block(hm.group(1), start + 1, data, body_line=i + 2))
        i += 1
    return blocks


def body_shape(body: list[str]) -> tuple[int, list[tuple[str, str]], list[str]]:
    """Steps (## lines), (fence, id) sequence and fence ids of a lesson body."""
    steps, seq, inside, buf, kind = 0, [], None, [], ""
    for line in body:
        m = FENCE.match(line)
        if inside is None and m:
            inside, kind, buf = m.group(1)[0], (m.group(2) or ""), []
            continue
        if inside and line.strip().startswith(inside * 3):
            if kind in ID_FENCES:
                fid = ""
                try:
                    data = yaml.safe_load("\n".join(buf))
                    if isinstance(data, dict):
                        fid = str(data.get("id", ""))
                except yaml.YAMLError:
                    fid = "?"
                seq.append((kind, fid))
            inside = None
            continue
        if inside:
            buf.append(line)
        elif line.startswith("## "):
            steps += 1
    return steps, seq, [fid for _, fid in seq if fid]


def quiz_answer_error(q: dict) -> str | None:
    """Validate grading data in the canonical (Persian) fence, not its translation."""
    kind = q.get("type")
    a = q.get("answer")

    def index(v: object, size: int) -> bool:
        return type(v) is int and 0 <= v < size

    def finite(v: object) -> bool:
        return type(v) is int or (type(v) is float and math.isfinite(v))

    def rows(name: str) -> list:
        value = q.get(name)
        return value if isinstance(value, list) else []

    if kind == "text":
        return None  # self-checked, intentionally has no answer key
    if a is None:
        return "missing answer key"
    if kind == "numeric":
        ok = finite(a)
    elif kind == "tf":
        ok = type(a) is bool
    elif kind == "mcq":
        ok = index(a, len(rows("choices")))
    elif kind == "multi":
        ok = (
            isinstance(a, list)
            and bool(a)
            and all(index(v, len(rows("choices"))) for v in a)
            and len(set(a)) == len(a)
        )
    elif kind in ("vector", "fill"):
        ok = isinstance(a, list) and bool(a) and all(finite(v) for v in a)
        if ok and kind == "fill":
            ok = len(a) == str(q.get("tex", "")).count(r"\square")
    elif kind == "matrix":
        ok = (
            isinstance(a, list)
            and bool(a)
            and all(isinstance(r, list) and r and all(finite(v) for v in r) for r in a)
            and all(len(r) == len(a[0]) for r in a)
        )
    elif kind == "order":
        n = len(rows("items"))
        ok = (
            isinstance(a, list)
            and len(a) == n > 0
            and all(index(v, n) for v in a)
            and len(set(a)) == n
        )
    elif kind == "sort":
        ok = (
            isinstance(a, list)
            and len(a) == len(rows("items")) > 0
            and all(index(v, len(rows("bins"))) for v in a)
        )
    elif kind == "match":
        left, right = len(rows("left")), len(rows("right"))
        ok = (
            isinstance(a, list)
            and len(a) == left > 0
            and all(
                isinstance(pair, list)
                and len(pair) == 2
                and index(pair[0], left)
                and index(pair[1], right)
                for pair in a
            )
            and len({pair[0] for pair in a}) == left
        )
    elif kind == "spot":
        ok = index(a, len(rows("lines")))
    else:
        return None  # other question types are validated by the website importer
    return None if ok else f"invalid {kind} answer key: {a!r}"


def pylab_error(data: object) -> str | None:
    """Fields of a `pylab` fence; the Persian half carries the code."""
    if not isinstance(data, dict):
        return "pylab must be a YAML mapping"
    for key in ("id", "title", "code", "output"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            return f"pylab needs '{key}'"
    for key in ("code", "output"):
        if len(data[key]) > 4000:
            return f"'{key}' is at most 4000 characters"
    timeout = data.get("timeout", 10)
    if type(timeout) is not int or not 1 <= timeout <= 30:
        return "'timeout' is 1-30 seconds"
    return None


def check_quiz_answers(block: Block, filename: str, rep: Report) -> None:
    fence = None
    kind = None
    lines = []
    start = block.body_line
    for line_no, line in enumerate(block.body, block.body_line):
        if fence is None:
            m = FENCE.match(line)
            if m:
                fence, kind, lines, start = m.group(1), m.group(2), [], line_no
        elif re.fullmatch(re.escape(fence[0]) + "{" + str(len(fence)) + ",}", line.strip()):
            if kind == "quiz":
                where = f"{filename}:{start}"
                try:
                    q = yaml.safe_load("\n".join(lines))
                except yaml.YAMLError:
                    rep.err(where, "invalid quiz YAML")
                else:
                    if not isinstance(q, dict):
                        rep.err(where, "quiz must be a YAML mapping")
                    elif problem := quiz_answer_error(q):
                        rep.err(where, f"{q.get('id', '<no id>')}: {problem}")
            elif kind == "pylab":
                where = f"{filename}:{start}"
                try:
                    problem = pylab_error(yaml.safe_load("\n".join(lines)))
                except yaml.YAMLError:
                    problem = "invalid pylab YAML"
                if problem:
                    rep.err(where, problem)
            fence = None
        else:
            lines.append(line)


def check_course(course_dir: Path) -> Report:
    rep = Report()
    meta_path = course_dir / "course.json"
    if not meta_path.exists():
        rep.err(course_dir.name, "course.json is missing")
        return rep
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    slug = meta.get("slug")
    locales = meta.get("locales", ["fa", "en"])
    files = [course_dir / f for f in meta.get("files", [])]
    for extra in sorted(course_dir.glob("**/*.lmd")):
        if extra not in files:
            rep.warn(extra.name, "file is not listed in course.json 'files'")

    chapters: dict[str, int] = {}
    lessons: dict[str, str] = {}
    requires: list[tuple[str, str, str]] = []
    ids = {loc: {} for loc in locales}
    terms: set[str] = set()
    for path in files:
        if not path.exists():
            rep.err(path.name, "listed in course.json but missing")
            continue
        blocks = parse(path, rep)
        if not blocks or blocks[0].kind != "bundle":
            rep.err(path.name, "first header must be '@@@ bundle'")
            continue
        head = blocks[0].data
        if head.get("version") != 2 or head.get("course") != slug:
            rep.err(f"{path.name}:1", f"bundle needs version: 2 and course: {slug}")
        parent: Block | None = None
        seen_loc: dict[str, Block] = {}

        def close(p: Block | None) -> None:
            if p is None or p.kind == "glossary":
                return
            for loc in locales:
                if loc not in seen_loc:
                    rep.err(f"{path.name}:{p.line}", f"{p.kind} '{p.data.get('slug')}' has no '{loc}'")
            if p.kind == "lesson" and all(l in seen_loc for l in ("fa", "en")):
                check_quiz_answers(seen_loc["fa"], path.name, rep)
                fa, en = (body_shape(seen_loc[l].body) for l in ("fa", "en"))
                where = f"{path.name}:{p.line} ({p.data.get('slug')})"
                if fa[0] != en[0]:
                    rep.err(where, f"fa has {fa[0]} '##' steps, en has {en[0]}")
                if fa[1] != en[1]:
                    rep.err(where, "fa and en have different fence (type, id) sequences")
                for loc, shape in (("fa", fa), ("en", en)):
                    for fid in shape[2]:
                        if fid in ids[loc]:
                            rep.err(where, f"{loc} fence id '{fid}' repeats (first in {ids[loc][fid]})")
                        ids[loc][fid] = p.data.get("slug")

        for b in blocks[1:]:
            where = f"{path.name}:{b.line}"
            if b.kind in ("fa", "en"):
                if parent is None or parent.kind == "glossary":
                    rep.err(where, f"'@@@ {b.kind}' must follow a chapter or lesson")
                elif b.kind in seen_loc:
                    rep.err(where, f"second '{b.kind}' for the same {parent.kind}")
                if not b.data.get("title"):
                    rep.err(where, "title is required")
                if parent is not None and parent.kind == "chapter" and any(x.strip() for x in b.body):
                    rep.err(where, "a chapter has no body")
                seen_loc[b.kind] = b
                continue
            close(parent)
            parent, seen_loc = b, {}
            s = b.data.get("slug")
            if b.kind == "chapter":
                if not isinstance(s, str) or not SLUG.match(s):
                    rep.err(where, "chapter slug must be lowercase-with-dashes")
                elif s in chapters:
                    rep.err(where, f"chapter '{s}' repeats")
                if not isinstance(b.data.get("position"), int):
                    rep.err(where, "chapter needs an integer position")
                chapters[str(s)] = b.data.get("position", -1)
            elif b.kind == "lesson":
                if not isinstance(s, str) or not SLUG.match(s):
                    rep.err(where, "lesson slug must be lowercase-with-dashes")
                elif s in lessons:
                    rep.err(where, f"lesson '{s}' repeats (also in chapter {lessons[s]})")
                ch = b.data.get("chapter")
                if ch not in chapters:
                    rep.err(where, f"chapter '{ch}' is not declared before this lesson")
                lessons[str(s)] = str(ch)
                if b.data.get("kind", "lesson") not in KINDS:
                    rep.err(where, f"kind must be one of {sorted(KINDS)}")
                for c in b.data.get("concepts") or []:
                    if not SLUG.match(str(c)):
                        rep.err(where, f"concept '{c}' is not a slug")
                for r in b.data.get("requires") or []:
                    requires.append((where, str(s), str(r)))
            elif b.kind == "glossary":
                if any(x.strip() for x in b.body):
                    rep.err(where, "glossary has no body")
                for t in b.data.get("terms") or []:
                    ts = str((t or {}).get("slug", ""))
                    if not SLUG.match(ts):
                        rep.err(where, f"glossary slug '{ts}' is not a slug")
                    if ts in terms:
                        rep.err(where, f"glossary slug '{ts}' repeats")
                    terms.add(ts)
                    for loc in locales:
                        if not (t or {}).get(loc):
                            rep.err(where, f"glossary term '{ts}' has no '{loc}'")
                        if not (t or {}).get(f"def_{loc}"):
                            rep.warn(where, f"glossary term '{ts}' has no 'def_{loc}'")
            elif b.kind != "bundle":
                rep.err(where, f"unknown header type '{b.kind}'")
            else:
                rep.err(where, "second '@@@ bundle' header")
        close(parent)
    for where, lesson, r in requires:
        if r not in lessons:
            rep.err(where, f"'{lesson}' requires unknown lesson '{r}'")
    return rep


def build(course_dir: Path) -> str:
    meta = json.loads((course_dir / "course.json").read_text(encoding="utf-8"))
    out: list[str] = []
    for i, name in enumerate(meta["files"]):
        text = (course_dir / name).read_text(encoding="utf-8")
        if i:
            text = re.sub(r"\A@@@ bundle\n.*?^@@@\n", "", text, count=1, flags=re.S | re.M)
        out.append(text if text.endswith("\n") else text + "\n")
    return "".join(out)


def outline(course_dir: Path) -> None:
    rep = Report()
    meta = json.loads((course_dir / "course.json").read_text(encoding="utf-8"))
    for name in meta["files"]:
        for b in parse(course_dir / name, rep):
            if b.kind == "chapter":
                print(f"\n[{b.data.get('position')}] {b.data.get('slug')}  ({name})")
            elif b.kind == "lesson":
                req = ", ".join(b.data.get("requires") or [])
                print(f"   {b.data.get('slug'):<34} {b.data.get('kind', 'lesson'):<7} <- {req}")
            elif b.kind == "glossary":
                print(f"\nglossary: {len(b.data.get('terms') or [])} terms  ({name})")


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in {"check", "build", "outline"}:
        print(__doc__)
        return 2
    cmd, rest = argv[0], argv[1:]
    if cmd == "check":
        dirs = [Path(a).resolve() for a in rest] or sorted(p for p in COURSES.iterdir() if p.is_dir())
        bad = 0
        for d in dirs:
            rep = check_course(d)
            for w in rep.warnings:
                print(f"warning  {d.name}/{w}")
            for e in rep.errors:
                print(f"ERROR    {d.name}/{e}")
            print(f"{d.name}: {len(rep.errors)} errors, {len(rep.warnings)} warnings")
            bad += len(rep.errors)
        return 1 if bad else 0
    if not rest:
        print("give a course slug, e.g. elementary-linear-algebra")
        return 2
    course_dir = COURSES / rest[0]
    if cmd == "outline":
        outline(course_dir)
        return 0
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    target = dist / f"{rest[0]}.bundle.lmd"
    target.write_text(build(course_dir), encoding="utf-8", newline="\n")
    print(f"wrote {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
