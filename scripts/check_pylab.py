#!/usr/bin/env python3
"""Run every `pylab` fence that carries code and compare its printed output.

    python scripts/check_pylab.py [file.lmd ...]

Without arguments it checks every chapter under courses/. The code comes from
this repository and runs with `python -I`; CI runs it without secrets.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FENCE = re.compile(r"^(`{3,}|~{3,})\s*pylab\s*\n(.*?)^\1\s*$", re.M | re.S)


def run_lab(data: dict) -> str | None:
    """None when the code prints `output`, otherwise what went wrong."""
    try:
        done = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", "-c", data["code"]],
            capture_output=True,
            encoding="utf-8",
            timeout=data.get("timeout", 10),
        )
    except subprocess.TimeoutExpired:
        return "timed out"
    if done.returncode:
        return "failed: " + (done.stderr.strip().splitlines() or ["no message"])[-1]
    if done.stdout.strip() != str(data.get("output", "")).strip():
        return f"printed {done.stdout.strip()!r}, 'output' says {str(data.get('output', '')).strip()!r}"
    return None


def check_file(path: Path) -> tuple[int, list[str]]:
    text = path.read_text(encoding="utf-8")
    ran, errors = 0, []
    for match in FENCE.finditer(text):
        data = yaml.safe_load(match.group(2))
        if not isinstance(data, dict) or "code" not in data:
            continue  # the English half has no code
        ran += 1
        if problem := run_lab(data):
            line = text.count("\n", 0, match.start()) + 1
            errors.append(f"{path.name}:{line} {data.get('id')}: {problem}")
    return ran, errors


def main(argv: list[str]) -> int:
    paths = [Path(a) for a in argv] or sorted((ROOT / "courses").glob("*/chapters/*.lmd"))
    total, failures = 0, []
    for path in paths:
        ran, errors = check_file(path)
        total += ran
        failures += errors
    for failure in failures:
        print(f"ERROR    {failure}")
    print(f"pylab: {total} labs run, {len(failures)} errors")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
