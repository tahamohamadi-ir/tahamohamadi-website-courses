"""Export merged bilingual bodies using the actual backend parser."""
import json,re,sys
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
sys.path.insert(0,str(ROOT/"scripts"))
from lmdkit import build
from apps.composition.lmd_bundle import check_bundle
checked=check_bundle(build(ROOT/"courses/discrete-mathematics"))
if not checked.ok:
    raise SystemExit(json.dumps(checked.report(),ensure_ascii=False))
records=[]
for lesson in checked.lessons:
    for locale,body in lesson.bodies.items():
        widgets=[]
        for m in re.finditer(r"^\x60\x60\x60(widget [^\n]+|diagram)\n([\s\S]*?)^\x60\x60\x60\s*$",body,re.M):
            data=yaml.safe_load(m.group(2))
            kind=m.group(1).strip()
            vectors=sum("vector" in item for item in data.get("items",[])) if kind=="diagram" else 0
            widgets.append({"type":kind,"id":data["id"],"vectors":vectors})
        records.append({"slug":lesson.slug,"locale":locale,"body":body,"widgets":widgets})
assert len(records)==112
assert sum(len(r["widgets"]) for r in records)==162
Path(sys.argv[2]).write_text(json.dumps(records,ensure_ascii=False),encoding="utf-8")
print("Backend merge: 112 localized lessons, 162 visual fences")
