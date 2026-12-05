# Scientific and editorial quality gates / معیار کیفیت
    
A lesson can be shared as an authored draft, editorially reviewed, independently reviewed, or published. These are separate states: never claim independent review without a reviewer and dated scope. Store review evidence, not just a label.
    
| Gate | Required evidence |
|---|---|
| Scope | Intended audience, prerequisites, measurable outcomes, source map and explicitly excluded topics |
| Scientific review | Verify definitions, hypotheses, units, notation, edge cases, uncertainty, numerical answers and claims against primary references; separate fact, analogy and hypothesis |
| Pedagogy | Follow AUTHORING.md; fresh examples, independent exercises, reasoning feedback, retrieval cards; choose visuals that teach, not decorate |
| Bilingual parity | Same steps, fences, IDs, canonical answers and mathematical meaning; natural Persian and English; stable terminology |
| Technical | Run local checker, unit tests, bundle build and full CMS dry run before content merge |
| Practical labs | Pinned environment, inputs, seed, expected output/tolerance, baseline and failure case; runnable from clean setup; no private datasets |
| Human and industrial safety | No unsupervised hazardous experiments, clinical claims without validation, or personal data without authorization; simulation first |
| Publication | Review actual mobile/desktop pages in both languages, keyboard use, formula/quiz rendering, links, citations, revision date and errata channel |
    
For non-visual topics use a meaningful static table, worked example or text fallback rather than a misleading decorative widget. Document any justified exception to the lesson template. Record failing checks and do not mark a release reviewed until resolved or explicitly scoped out.
    
A review record should identify commit SHA, course/lesson slug, sources checked, reviewer role, findings and severity, fixes, remaining limitations, and date. A corrected grading key requires independent recomputation or a test case. Reported findings: blocker (unsafe/wrong answer), major (wrong reasoning or broken prerequisite), minor (wording/presentation). Blockers and major findings must be resolved before claiming readiness.
