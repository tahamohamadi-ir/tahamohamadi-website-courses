#!/usr/bin/env python3
"""Editorial, humanization, and visual-quality audit for LMD Bundle v2 courses.

Usage:
    python scripts/quality_audit.py                              # all courses
    python scripts/quality_audit.py courses/calculus             # one course
    python scripts/quality_audit.py courses/calculus/chapters/01-functions-and-limits.lmd --strict --verbose

Complements ``scripts/lmdkit.py`` (syntax & bilingual structure) by flagging
editorial defects that pass structural lint:
  - DUP_CAP_ALT       widget/diagram/chart caption copied verbatim into alt
  - DUP_PROSE_CAP     caption copied verbatim from surrounding lesson prose
  - DUP_SUMMARY_CARDS review-card questions copied verbatim into :::summary
  - DUP_REVEAL_EXPLAIN :::reveal text copied verbatim from a quiz explain field
  - TELEGRAPHIC_QUIZ  clipped quiz prompt (<= 4 words)
  - UNICODE_MATH      bare Unicode math symbols outside KaTeX ($...$ / $$...$$)
  - NO_TERM_LINK      lesson lists glossary concepts but has no :term[...]{id=...}
  - REGISTER_DRIFT    Persian register mixes informal (تو) and formal (شما), or
                      deviates from the target register
  - ZWNJ_ISSUE        missing Persian half-space (ZWNJ) in common verb/suffix forms
  - AI_PROSE_TELL     generic LLM phrasing or stock fillers in FA or EN
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
COURSES = ROOT / "courses"

HEADER_RE = re.compile(r"^@@@ ([a-z]+)\s*$")
FENCE_OPEN_RE = re.compile(r"^(`{3,}|~{3,})\s*([a-z]+)?(?:\s+([a-z0-9-]+))?")

UNICODE_MATH_RE = re.compile(r"[√²³⁴≤≥≠∧∨¬∘∞±]")
ZWNJ_ISSUE_RE = re.compile(
    r"(?:^|[\s(«\"'])(?:می|نمی)\s+[آ-ی]|"
    r"[آ-ی]\s+(?:ها|های|هایی|هایش|هایم|هایت|هایشان|ترین|تر)(?:[\s.,،؛:؟!)\]»\"']|$)"
)
FORMAL_FA_RE = re.compile(
    r"(?<![آ-ی])(?:کنید|ببینید|بنویسید|محاسبه کنید|فرض کنید|دارید|بگیرید|بگذارید|"
    r"بررسی کنید|تعیین کنید|تشخیص دهید|پیدا کنید|انتخاب کنید|بخوانید|بزنید)(?![آ-ی])"
)
INFORMAL_FA_RE = re.compile(
    r"(?<![آ-ی])(?:حساب کن|ببین|بنویس|فرض کن|بگیر|تغییر بده|تعیین کن|تشخیص بده|"
    r"پیدا کن|بگذار|بررسی کن|انتخاب کن|بخوان|بزن|بکش|بدان|بگو)(?![آ-ی])"
)

EN_AI_TELLS = re.compile(
    r"\b(?:delve|tapestry|testament|plays a crucial role|underscores? the importance|"
    r"more than just|not simply\b.{1,35}\bbut|not just\b.{1,35}\bbut|"
    r"rather than simply|serves as a|stands as a|bridges the gap|"
    r"heavy lifting|crystal clear|why\s+\w+\s+matters|this matters because)\b",
    re.IGNORECASE,
)
FA_AI_TELLS = re.compile(
    r"(?:نقش حیاتی|نقش کلیدی|بسیار حائز اهمیت|در دنیای امروز|شایان ذکر است|"
    r"نه تنها .{1,35} بلکه)"
)

VISUAL_FENCES = {"widget", "diagram", "chart"}


@dataclass(frozen=True)
class Finding:
    code: str
    lesson: str
    locale: str
    message: str
    file: str


@dataclass
class AuditSummary:
    files_checked: int = 0
    lessons_checked: int = 0
    findings: list[Finding] = field(default_factory=list)

    def counts(self) -> Counter:
        return Counter(f.code for f in self.findings)


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def _strip_latex(text: str) -> str:
    no_disp = re.sub(r"\$\$[\s\S]*?\$\$", " MATH ", text)
    return re.sub(r"\$[^$\n]+\$", " MATH ", no_disp)


def _strip_fences(body: str) -> str:
    out: list[str] = []
    fence: str | None = None
    for line in body.splitlines():
        if fence is None:
            m = FENCE_OPEN_RE.match(line)
            if m:
                fence = m.group(1)[0] * len(m.group(1))
                continue
            out.append(line)
        else:
            s = line.strip()
            if s.startswith(fence) and set(s) <= {fence[0]}:
                fence = None
    return "\n".join(out)


def _extract_fences(body: str) -> list[tuple[str, str, object]]:
    """Return list of (lang, subkind, parsed_yaml) for fenced YAML blocks."""
    fences: list[tuple[str, str, object]] = []
    fence: str | None = None
    lang = ""
    sub = ""
    buf: list[str] = []
    for line in body.splitlines():
        if fence is None:
            m = FENCE_OPEN_RE.match(line)
            if m:
                fence = m.group(1)[0] * len(m.group(1))
                lang = (m.group(2) or "").lower()
                sub = (m.group(3) or "").lower()
                buf = []
        else:
            s = line.strip()
            if s.startswith(fence) and set(s) <= {fence[0]}:
                if lang in VISUAL_FENCES | {"quiz", "cards", "derive", "conceptmap", "pylab"}:
                    try:
                        data = yaml.safe_load("\n".join(buf))
                    except yaml.YAMLError:
                        data = None
                    fences.append((lang, sub, data))
                fence = None
            else:
                buf.append(line)
    return fences


def _parse_lessons(path: Path) -> list[dict]:
    """Parse lessons from a chapter .lmd file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    blocks: list[tuple[str, dict, list[str]]] = []
    i = 0
    fence: str | None = None
    while i < len(lines):
        line = lines[i]
        if fence is None:
            m = FENCE_OPEN_RE.match(line)
            if m and blocks:
                fence = m.group(1)[0] * len(m.group(1))
        else:
            s = line.strip()
            if s.startswith(fence) and set(s) <= {fence[0]}:
                fence = None
        hm = HEADER_RE.match(line) if fence is None else None
        if not hm:
            if blocks and blocks[-1][0] in ("fa", "en"):
                blocks[-1][2].append(line)
            i += 1
            continue
        kind = hm.group(1)
        i += 1
        raw: list[str] = []
        while i < len(lines) and lines[i] != "@@@":
            raw.append(lines[i])
            i += 1
        try:
            data = yaml.safe_load("\n".join(raw)) or {}
        except yaml.YAMLError:
            data = {}
        blocks.append((kind, data if isinstance(data, dict) else {}, []))
        i += 1

    lessons: list[dict] = []
    cur: dict | None = None
    for kind, data, body in blocks:
        if kind == "lesson":
            cur = {"meta": data, "fa": "", "en": ""}
            lessons.append(cur)
        elif kind in ("fa", "en") and cur is not None:
            cur[kind] = "\n".join(body)
        elif kind in ("chapter", "glossary"):
            cur = None
    return lessons


def _load_glossary_slugs(course_dir: Path) -> set[str]:
    slugs: set[str] = set()
    for rel in ("glossary.lmd", "resources/glossary.lmd"):
        gpath = course_dir / rel
        if gpath.exists():
            txt = gpath.read_text(encoding="utf-8")
            slugs.update(re.findall(r"^\s*-\s*slug:\s*[\"']?([a-z0-9-]+)[\"']?", txt, re.M))
    return slugs


def audit_lesson(
    lesson: dict,
    *,
    filename: str,
    glossary_slugs: set[str],
    target_register: str = "to",
) -> list[Finding]:
    findings: list[Finding] = []
    meta = lesson["meta"]
    slug = str(meta.get("slug") or "<unknown>")
    kind = str(meta.get("kind") or "lesson")
    fa_body = lesson.get("fa", "")
    en_body = lesson.get("en", "")

    def add(code: str, locale: str, message: str) -> None:
        findings.append(Finding(code, slug, locale, message, filename))

    for loc, body in (("fa", fa_body), ("en", en_body)):
        if not body.strip():
            continue
        fences = _extract_fences(body)
        prose = _strip_fences(body)
        prose_norm = _norm(prose)

        # 1 & 2. Caption vs alt and prose vs caption duplication
        for lang, _sub, data in fences:
            if lang not in VISUAL_FENCES or not isinstance(data, dict):
                continue
            cap = _norm(str(data.get("caption") or ""))
            alt = _norm(str(data.get("alt") or ""))
            fid = str(data.get("id") or lang)
            if cap and alt and cap == alt:
                add("DUP_CAP_ALT", loc, f"{fid}: caption and alt are identical")
            if cap and len(cap) >= 25 and cap in prose_norm:
                add("DUP_PROSE_CAP", loc, f"{fid}: caption is copied verbatim from lesson prose")

        # 3. Summary vs review cards duplication
        sum_m = re.search(r"(?ms)^:::summary\b[^\n]*\n(.*?)^:::\s*$", prose)
        card_qs: list[str] = []
        for lang, _sub, data in fences:
            if lang == "cards" and isinstance(data, list):
                for item in data:
                    if isinstance(item, dict) and item.get("q"):
                        q = _norm(str(item["q"]))
                        if len(q) >= 8:
                            card_qs.append(q)
        if sum_m and card_qs:
            sum_norm = _norm(sum_m.group(1))
            hits = sum(1 for q in card_qs if q in sum_norm)
            if hits >= 2:
                add("DUP_SUMMARY_CARDS", loc, f"summary repeats {hits} review-card prompts verbatim")

        # 4. Reveal vs quiz explain duplication
        explains: set[str] = set()
        for lang, _sub, data in fences:
            if lang == "quiz" and isinstance(data, dict):
                exp = _norm(str(data.get("explain") or ""))
                if len(exp) >= 12:
                    explains.add(exp)
        for rev_m in re.finditer(r"(?ms)^:::reveal\b[^\n]*\n(.*?)^:::\s*$", prose):
            rev_norm = _norm(rev_m.group(1))
            if rev_norm and rev_norm in explains:
                add("DUP_REVEAL_EXPLAIN", loc, ":::reveal is copied verbatim from quiz explain")

        # 5. Telegraphic quiz prompts
        for lang, _sub, data in fences:
            if lang == "quiz" and isinstance(data, dict):
                prompt = _norm(str(data.get("prompt") or ""))
                fid = str(data.get("id") or "quiz")
                if prompt and len(prompt.split()) <= 4:
                    add("TELEGRAPHIC_QUIZ", loc, f"{fid}: prompt has only {len(prompt.split())} words ({prompt!r})")

        # 6. Bare Unicode math outside LaTeX in prose and quiz text
        prose_no_tex = _strip_latex(prose)
        m_uni = UNICODE_MATH_RE.search(prose_no_tex)
        if m_uni:
            add("UNICODE_MATH", loc, f"bare Unicode math symbol {m_uni.group(0)!r} in prose outside $...$")
        else:
            for lang, _sub, data in fences:
                if lang == "quiz" and isinstance(data, dict):
                    fields = [str(data.get(k) or "") for k in ("prompt", "explain", "hint")]
                    choices = data.get("choices") or []
                    if isinstance(choices, list):
                        fields.extend(str(c) for c in choices)
                    joined = _strip_latex(" ".join(fields))
                    qm = UNICODE_MATH_RE.search(joined)
                    if qm:
                        add(
                            "UNICODE_MATH",
                            loc,
                            f"{data.get('id', 'quiz')}: bare Unicode math {qm.group(0)!r} outside $...$",
                        )
                        break

        # 7. AI prose tells
        if loc == "en":
            tm = EN_AI_TELLS.search(prose)
            if tm:
                add("AI_PROSE_TELL", "en", f"generic LLM phrasing: {tm.group(0)!r}")
        else:
            tm = FA_AI_TELLS.search(prose)
            if tm:
                add("AI_PROSE_TELL", "fa", f"generic phrasing: {tm.group(0)!r}")

    # 8. Persian-specific checks
    if fa_body.strip():
        fa_prose = _strip_fences(fa_body)
        # Glossary linking (for conceptual lessons whose concepts exist in glossary)
        concepts = meta.get("concepts") or []
        if kind == "lesson" and isinstance(concepts, list) and glossary_slugs:
            if any(str(c) in glossary_slugs for c in concepts) and ":term[" not in fa_prose:
                add("NO_TERM_LINK", "fa", "lesson lists glossary concepts but has zero :term[...]{id=...} links")

        # Register consistency
        formal_n = len(FORMAL_FA_RE.findall(fa_prose))
        informal_n = len(INFORMAL_FA_RE.findall(fa_prose))
        if formal_n >= 2 and informal_n >= 2:
            add("REGISTER_DRIFT", "fa", f"mixed Persian register ({informal_n} informal vs {formal_n} formal)")
        elif target_register == "to" and formal_n >= 2 and formal_n > informal_n:
            add("REGISTER_DRIFT", "fa", f"uses formal شما ({formal_n} hits) instead of target informal تو")
        elif target_register == "shoma" and informal_n >= 2 and informal_n > formal_n:
            add("REGISTER_DRIFT", "fa", f"uses informal تو ({informal_n} hits) instead of target formal شما")

        # ZWNJ check (outside LaTeX and :en[...])
        fa_clean = re.sub(r":en\[[^\]]*\]", " ", _strip_latex(fa_prose))
        zm = ZWNJ_ISSUE_RE.search(fa_clean)
        if zm:
            add("ZWNJ_ISSUE", "fa", f"missing ZWNJ near {zm.group(0).strip()!r}")

    return findings


def audit_path(target: Path, *, target_register: str = "to") -> AuditSummary:
    summary = AuditSummary()
    files: list[tuple[Path, Path]] = []  # (course_dir, chapter_file)
    if target.is_file():
        # resolve course_dir as parent of chapters/
        cdir = target.parent.parent if target.parent.name == "chapters" else target.parent
        files.append((cdir, target))
    elif (target / "chapters").is_dir():
        for ch in sorted((target / "chapters").glob("*.lmd")):
            files.append((target, ch))
    else:
        for cdir in sorted(target.iterdir()):
            if cdir.is_dir() and (cdir / "chapters").is_dir():
                for ch in sorted((cdir / "chapters").glob("*.lmd")):
                    files.append((cdir, ch))

    glossary_cache: dict[Path, set[str]] = {}
    for cdir, ch_file in files:
        summary.files_checked += 1
        if cdir not in glossary_cache:
            glossary_cache[cdir] = _load_glossary_slugs(cdir)
        rel_name = str(ch_file.relative_to(ROOT)) if ch_file.is_relative_to(ROOT) else ch_file.name
        for lesson in _parse_lessons(ch_file):
            summary.lessons_checked += 1
            summary.findings.extend(
                audit_lesson(
                    lesson,
                    filename=rel_name,
                    glossary_slugs=glossary_cache[cdir],
                    target_register=target_register,
                )
            )
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit editorial and humanization quality of LMD courses.")
    parser.add_argument("target", nargs="?", default=str(COURSES), help="Course dir, chapter .lmd file, or courses root")
    parser.add_argument("--register", choices=("to", "shoma", "any"), default="to", help="Target Persian register")
    parser.add_argument("--strict", action="store_true", help="Exit with code 1 when any finding is reported")
    parser.add_argument("--verbose", action="store_true", help="Print every individual finding")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args(argv)

    target = Path(args.target)
    if not target.is_absolute():
        target = (Path.cwd() / target).resolve()
    if not target.exists():
        print(f"error: path not found: {target}", file=sys.stderr)
        return 2

    reg = "" if args.register == "any" else args.register
    summary = audit_path(target, target_register=reg)
    counts = summary.counts()

    if args.json:
        payload = {
            "files_checked": summary.files_checked,
            "lessons_checked": summary.lessons_checked,
            "total_findings": len(summary.findings),
            "counts": dict(counts),
            "findings": [f.__dict__ for f in summary.findings] if args.verbose else [],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(
            f"Quality audit: {summary.files_checked} files, {summary.lessons_checked} lessons, "
            f"{len(summary.findings)} findings"
        )
        if counts:
            for code, n in sorted(counts.items()):
                print(f"  {code:20s} {n}")
        if args.verbose and summary.findings:
            print("")
            for f in summary.findings:
                print(f"  [{f.code}] {f.file} :: {f.lesson} ({f.locale}) — {f.message}")

    return 1 if (args.strict and summary.findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
