"""Print the site's answer to a course sync as Markdown (for the job summary).

Usage: python scripts/sync_report.py <course-slug> <http-code> <answer.json>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main(slug: str, code: str, path: str) -> int:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        print(f"### {slug}: HTTP {code}, no readable answer\n")
        return 1
    if code != "200" or data.get("ok") is False:
        mode = "failed"
    else:
        mode = "dry run" if data.get("dryRun") else "synced"
    print(f"### {slug}: HTTP {code} ({mode})\n")
    if data.get("message"):
        print(f"- {data['message']}")
    for err in data.get("errors") or []:
        print(f"- error {err.get('code')}: {err.get('message')} (line {err.get('line')})")
    for lesson in data.get("lessons") or []:
        for err in lesson.get("errors") or []:
            print(
                f"- {lesson['slug']}: {err.get('code')} {err.get('message')} "
                f"({err.get('locale') or ''} line {err.get('line')})"
            )
    changed = [x["slug"] for x in data.get("lessons") or [] if x.get("action") != "unchanged"]
    rows = [
        ("Changed lessons", changed),
        ("New drafts (publish them in the admin)", data.get("newDrafts") or []),
        ("Live lessons published again", data.get("republished") or []),
        ("Changed chapters", sorted((data.get("chapters") or {}).keys())),
        ("In the site but not in this repository", data.get("notInBundle") or []),
    ]
    for title, items in rows:
        if items:
            print(f"- {title} ({len(items)}): {', '.join(items)}")
    if mode == "synced" and data.get("ok"):
        built = "requested" if data.get("rebuildRequested") else "not needed"
        print(f"- Site rebuild: {built}")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
