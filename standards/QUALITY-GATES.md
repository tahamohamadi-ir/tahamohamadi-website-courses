# Scientific and editorial quality gates / معیارهای کیفیت علمی و ویرایشی

A lesson can be shared as an **authored draft**, **editorially reviewed**, **independently reviewed**, or **published**. These are separate states: never claim independent review without a named reviewer and dated scope. Store review evidence, not just a label.

| Gate | Required evidence |
|---|---|
| Scope | Intended audience, prerequisites, measurable outcomes, source map, and explicitly excluded topics |
| Scientific review | Verify definitions, hypotheses, units, notation, edge cases, uncertainty, numerical answers, and claims against primary references; separate fact, analogy, and hypothesis |
| Pedagogy | Follow [`AUTHORING.md`](../AUTHORING.md); fresh examples with reasoning for every step, graduated hints, independent exercises, misconception-based distractors, retrieval cards, and layered depth (`::::depth`) where appropriate |
| Editorial & humanization | Natural, fluent teacher voice in both Persian (consistent direct «تو» register, clean ZWNJ, `:en[…]` wrappers) and English (idiomatic prose, never literal translation or LLM boilerplate). Zero telegraphic quiz stubs, zero verbatim copy-paste across `prose`/`caption`/`alt`, `reveal`/`explain`, or `summary`/`cards`. All math consistently in KaTeX (`$…$` / `$$…$$`), never mixed bare Unicode math. Link glossary terms with `:term[…]{id=…}` on first use |
| Visual & interactive fitness | Pick the widget, `scene`, `diagram`, `chart`, `planes3d`, `brainmap` (`model3d`/`explode`/`flow`), `derive`, `conceptmap`, or `pylab` that actually illuminates the concept; write a real descriptive `alt` distinct from `caption`. For non-visual topics, prefer a clear table or worked example over a decorative widget |
| Bilingual parity | Same steps, boxes, fences, IDs, canonical answers, and mathematical meaning; natural Persian and English; stable terminology |
| Technical | Zero errors in `scripts/lmdkit.py check`, `scripts/check_curriculum.py`, `scripts/check_pylab.py`, `scripts/quality_audit.py --strict` (on upgraded chapters), `unittest`, bundle build, and full CMS dry run before content merge |
| Practical labs | Standard-library or pinned environment, reproducible inputs, seed, expected output/tolerance, baseline and failure case; runnable from a clean setup; readable static fallback without JavaScript; no private datasets |
| Human and industrial safety | No unsupervised hazardous experiments, clinical claims without validation, or personal data without authorization; simulation first |
| Publication | Review rendered mobile and desktop pages in both languages (light and dark themes), keyboard access, RTL/LTR KaTeX rendering, interactive widgets, links, citations, revision date, and errata channel |

Document any justified exception to the lesson template (for instance, a purely lexical language lesson that uses structured tables and retrieval tasks instead of a graphical widget). Record failing checks and do not mark a release reviewed until resolved or explicitly scoped out.

A review record should identify commit SHA, course/lesson slug, sources checked, reviewer role, findings and severity, fixes, remaining limitations, and date. A corrected grading key requires independent recomputation or a unit test. Severity levels:
- **Blocker:** unsafe advice, broken syntax/parity, or wrong grading answer.
- **Major:** flawed reasoning, broken prerequisite, misleading visual, or missing essential step.
- **Minor:** wording polish, typography, or layout refinement.

Blockers and major findings must be resolved before claiming readiness.
