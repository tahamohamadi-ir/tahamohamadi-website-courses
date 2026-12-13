"""Package repository-owned course metadata alongside the unchanged LMD bundle."""
import json
import sys
from pathlib import Path


def payload(directory: Path, bundle: str) -> dict:
    manifest = json.loads((directory / "course.json").read_text(encoding="utf-8"))
    if manifest["slug"] != directory.name:
        raise ValueError("course folder and manifest slug disagree")
    keys = ("slug", "title", "description", "level", "source")
    return {"bundle": bundle, "metadata": {key: manifest[key] for key in keys}}


if __name__ == "__main__":
    path = Path(sys.argv[1])
    bundle = Path("dist", path.name + ".bundle.lmd").read_text(encoding="utf-8")
    Path("dist/sync.json").write_text(
        json.dumps(payload(path, bundle), ensure_ascii=False), encoding="utf-8"
    )
