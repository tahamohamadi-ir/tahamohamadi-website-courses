# Course Status Register — رجیستری وضعیت دوره‌ها

Evidence date: 2026-12-07. Repository main snapshot: `85f1d5d2c47c0318223d5cad357c3a1f21f0e6b2`. This is a dated audit, not a second canonical catalog. Recompute from course.json, LMD, catalog and current CI/CMS before continuing. Unknown means not verified, not failed. All counts in this document refer to that snapshot.

## Current inventory and release state

| Course slug | Chapters | Authored / expected | FA/EN structural pairs | Lessons with widget fence | Automated QA | Independent expert review | Git | CMS sync | Public FA/EN | Exact next action |
|---|---:|---|---:|---:|---|---|---|---|---|---|
| calculus | 11 | 71 / 71 existing scope | 71/71 | 71/71 | PASS | Pending | main | 200, no rebuild needed | Unknown/unknown | Run public acceptance for all 142 URLs and resolve draft publication; start at functions-and-domains; claim-level review pending. |
| elementary-linear-algebra | 14 | 73 / 73 existing scope | 73/73 | 44/73 | PASS | Pending | main | 200, no rebuild needed | Unknown/unknown | Add purposeful interaction to ch0 number-fields, then bounds-sup-inf; prioritize ch5 gram-matrix and norm-cauchy-angle. |
| discrete-mathematics | 10 | 67 / 67 planned slugs per release checklist | 67/67 | 67/67 | PASS | Pending | main | 200; 67 new drafts at last sync, rebuild requested | Unknown/unknown | Authorized CMS publication gate for propositions-and-connectives through discrete-optimization-project; verify all 134 public pages after review/publication. |
| statistics-and-probability | 18 | 93 / expected curriculum denominator unknown | 93/93 | 40/93 | PASS | Pending | main | 200, no rebuild needed | Unknown/unknown | Review ch11 moments-and-sufficiency through ch18 r-anova-and-regression-lab (32 beyond historical 61); add widget to random-variables and prioritize hypothesis testing/engineering. Check licensed SPSS execution separately. |
| cognitive-neuroscience | 4 | 20 / expected curriculum denominator unknown | 20/20 | 20/20 | PASS | Pending | main | 200, no rebuild needed | Unknown/unknown | Full review begins at ch1 cognitive-neuroscience-map, then neuro-methods and brain-modulation; map supplied lectures before adding neuroimaging/addiction/exercise/industry topics. |
| english-language | 3 | 75 / 75 current scope; 33 GFI + 34 VFI + 8 practice | 75/75 | 0/75 | PASS | Pending | main | 200, no rebuild needed | Unknown/unknown | VFI ch vocabulary: vocabulary-family-and-household onward (34); IELTS practice ielts-study-plan onward (8); audit audio, contextual exercises, feedback and retrieval. |
| **Total** | **60** | **399 authored** | **399/399** | **242/399** | **PASS** | **Pending** | | | **Unknown** | |

Manifest count equals 399 actual lesson blocks. All have one FA and one EN block and source_ref metadata. Presence does not prove semantic parity or scientific coverage. Expected for calculus/linear algebra/English is current declared scope, not external syllabus completeness. No claim that all authored lessons are scientifically complete.

## CI / release evidence

- [Check run 47807178121](https://github.com/tahamohamadi-ir/tahamohamadi-website-courses/actions/runs/47807178121): job 146588016326, six courses 0 errors/0 warnings; curriculum 0 errors; 61 unit tests; build all six successful. Observed prior CI, not a locally rerun test. 
- [Sync run 47807177995](https://github.com/tahamohamadi-ir/tahamohamadi-website-courses/actions/runs/47807177995): job 146588016127, all six HTTP 200 (synced); only discrete reported 67 changed lessons, 67 new drafts, 10 changed chapters, rebuild requested. Existing lessons in other five reported rebuild not needed. No independent proof of later publication, content of live pages, or CMS counts for the other five.
- Workflow contract: new lessons imported as drafts; previously live updated text republished. CMS and public page states remain distinct. Both public education indexes could not be fetched in this audit; no credentials or settings changed. Local clone unavailable (DNS), browser/runtime and human review not performed.
- Historical audits: [calculus QA](../courses/calculus/review/RELEASE-QA.md), [discrete release](../courses/discrete-mathematics/review/RELEASE-CHECKLIST.md), [linear algebra audit](LINEAR-ALGEBRA-EDITORIAL-AUDIT.md), [neuroscience targeted review](COGNITIVE-NEUROSCIENCE-TARGETED-REVIEW.md), [English audit](../courses/english-language/EDITORIAL-AUDIT.md), [statistics audit](../courses/statistics-and-probability/review/AUDIT-02.md).
- Release checklists in README/discrete/Statistics include outdated states relative to this CI: discrete is merged and synced, not verified public; statistics has 93 lessons in 18 chapters, not the historical 61 in 10; Mathematics for AI path still excludes discrete. Do not edit historical reports to imply past observations were false; add dated superseding evidence.

## Lesson-by-lesson inventory (actual chapter file paths, slugs, locale blocks, fences and reference pointers)

- [Calculus](course-studio-inventory/calculus.md)
- [Elementary Linear Algebra](course-studio-inventory/elementary-linear-algebra.md)
- [Discrete Mathematics](course-studio-inventory/discrete-mathematics.md)
- [Statistics 1–9](course-studio-inventory/statistics-and-probability-01-09.md), [10–18](course-studio-inventory/statistics-and-probability-10-18.md)
- [Cognitive Neuroscience](course-studio-inventory/cognitive-neuroscience.md)
- [English for IELTS](course-studio-inventory/english-language.md)

Widget is the exact fenced LMD widget marker only; 157 lessons without such a fence (29 linear algebra, 53 statistics, 75 English). Other interaction types may be present. Evaluate exceptions by teaching goal; no arbitrary quota. In English, quiz and retrieval exercises are meaningful; eight practice lessons have no cards fence, inspect suitability. Scientific accuracy, rights, accessibility, mobile, live rendering and semantic parity remain open. No new lesson ID is assigned until a verified curriculum gap is established.

## Planned catalog entries (39; not live courses)

Canonical [catalog](../curriculum/course-catalog.json). Current planned status is not evidence that a draft has no authored material. For each, the precise starting task is to inspect its planned specification and draft workspace, determine first missing lesson ID, and author only after source mapping; not covered by the 399 lessons. The AI track is a cross-course path, not an additional course.

| Slug | Domain | Canonical planned path | Next action |
|---|---|---|---|
| python-for-engineers | software | curriculum/planned-courses/python-for-engineers | Verify spec and draft; first missing lesson against prerequisites |
| software-engineering | software | curriculum/planned-courses/software-engineering | Verify spec and draft; first missing lesson against prerequisites |
| java-and-spring-boot | software | curriculum/planned-courses/java-and-spring-boot | Verify spec and draft; first missing lesson against prerequisites |
| data-engineering | data | curriculum/planned-courses/data-engineering | Verify spec and draft; first missing lesson against prerequisites |
| mathematical-optimization | math | curriculum/planned-courses/mathematical-optimization | Verify spec and draft; first missing lesson against prerequisites |
| spatial-geometry-and-transformations | math | curriculum/planned-courses/spatial-geometry-and-transformations | Verify spec and draft; first missing lesson against prerequisites |
| machine-learning-foundations | ai | curriculum/planned-courses/machine-learning-foundations | Verify spec and draft; first missing lesson against prerequisites |
| deep-learning | ai | curriculum/planned-courses/deep-learning | Verify spec and draft; first missing lesson against prerequisites |
| reinforcement-learning | ai | curriculum/planned-courses/reinforcement-learning | Verify spec and draft; first missing lesson against prerequisites |
| multimodal-learning | ai | curriculum/planned-courses/multimodal-learning | Verify spec and draft; first missing lesson against prerequisites |
| nlp-and-llms | language-ai | curriculum/planned-courses/nlp-and-llms | Verify spec and draft; first missing lesson against prerequisites |
| digital-signal-processing | signal | curriculum/planned-courses/digital-signal-processing | Verify spec and draft; first missing lesson against prerequisites |
| sensors-and-measurement-systems | sensing | curriculum/planned-courses/sensors-and-measurement-systems | Verify spec and draft; first missing lesson against prerequisites |
| sensor-fusion-and-state-estimation | sensing | curriculum/planned-courses/sensor-fusion-and-state-estimation | Verify spec and draft; first missing lesson against prerequisites |
| computer-vision | vision | curriculum/planned-courses/computer-vision | Verify spec and draft; first missing lesson against prerequisites |
| robotics-foundations | robotics | curriculum/planned-courses/robotics-foundations | Verify spec and draft; first missing lesson against prerequisites |
| robot-kinematics-and-dynamics | robotics | curriculum/planned-courses/robot-kinematics-and-dynamics | Verify spec and draft; first missing lesson against prerequisites |
| ros2-and-simulation | robotics | curriculum/planned-courses/ros2-and-simulation | Verify spec and draft; first missing lesson against prerequisites |
| control-theory | robotics | curriculum/planned-courses/control-theory | Verify spec and draft; first missing lesson against prerequisites |
| imitation-learning-and-skill-transfer | robot-learning | curriculum/planned-courses/imitation-learning-and-skill-transfer | Verify spec and draft; first missing lesson against prerequisites |
| embodied-ai | robot-learning | curriculum/planned-courses/embodied-ai | Verify spec and draft; first missing lesson against prerequisites |
| industrial-robotics-and-intelligent-manufacturing | industry | curriculum/planned-courses/industrial-robotics-and-intelligent-manufacturing | Verify spec and draft; first missing lesson against prerequisites |
| cognitive-modeling | cognition | curriculum/planned-courses/cognitive-modeling | Verify spec and draft; first missing lesson against prerequisites |
| human-motor-control-and-learning | cognition | curriculum/planned-courses/human-motor-control-and-learning | Verify spec and draft; first missing lesson against prerequisites |
| eeg-and-bci | cognition | curriculum/planned-courses/eeg-and-bci | Verify spec and draft; first missing lesson against prerequisites |
| human-computer-interaction | interaction | curriculum/planned-courses/human-computer-interaction | Verify spec and draft; first missing lesson against prerequisites |
| human-robot-interaction | interaction | curriculum/planned-courses/human-robot-interaction | Verify spec and draft; first missing lesson against prerequisites |
| data-visualization-and-storytelling | data | curriculum/planned-courses/data-visualization-and-storytelling | Verify spec and draft; first missing lesson against prerequisites |
| research-methods-and-experimental-design | research | curriculum/planned-courses/research-methods-and-experimental-design | Verify spec and draft; first missing lesson against prerequisites |
| trustworthy-ai-and-uncertainty | trust | curriculum/planned-courses/trustworthy-ai-and-uncertainty | Verify spec and draft; first missing lesson against prerequisites |
| scientific-writing-and-evaluation | research | curriculum/planned-courses/scientific-writing-and-evaluation | Verify spec and draft; first missing lesson against prerequisites |
| digital-health-and-wearable-ai | health | curriculum/planned-courses/digital-health-and-wearable-ai | Verify spec and draft; first missing lesson against prerequisites |
| cpp-and-embedded-systems | software | curriculum/planned-courses/cpp-and-embedded-systems | Verify spec and draft; first missing lesson against prerequisites |
| linux-and-devops | software | curriculum/planned-courses/linux-and-devops | Verify spec and draft; first missing lesson against prerequisites |
| mlops-and-reproducible-ai | data | curriculum/planned-courses/mlops-and-reproducible-ai | Verify spec and draft; first missing lesson against prerequisites |
| mathematical-prerequisites | math | curriculum/planned-courses/mathematical-prerequisites | Verify spec and draft; first missing lesson against prerequisites |
| numerical-methods | math | curriculum/planned-courses/numerical-methods | Verify spec and draft; first missing lesson against prerequisites |
| information-theory | math | curriculum/planned-courses/information-theory | Verify spec and draft; first missing lesson against prerequisites |
| stochastic-processes | math | curriculum/planned-courses/stochastic-processes | Verify spec and draft; first missing lesson against prerequisites |

## Mathematics for AI path

[Actual path](../curriculum/learning-paths/mathematics-for-ai.json) has 9 entries, status planned; discrete is authored in catalog but absent from sequence. Next: reconcile track README and path after verifying prerequisite order and public path contract; do not make competing courses for matrix calculus or probability. Frontend path publication is not implied by JSON.

## Continuation and decision log

- Date: 2026-12-07; base SHA above; no lesson changed. Docs-only review branch created to avoid triggering course sync.
- Sources: see [source register](COURSE_SOURCE_REGISTER.md); references recorded by scope, not wholesale verification.
- Automated checks: prior observed CI, no new local execution; independent review and public acceptance pending.
- Priority P0: publication reconciliation and scientific errors/keys; P1: targeted expert review of the recent statistics extension, VFI/practice and neuroscience; P2: missing meaningful visual interactions, assessment and accessibility improvements; P3: planned courses and track integration.
- Decisions: no CMS changes, no modifications to workflows, schema, auth, infrastructure, lesson slugs or main; no production publication during this read-only audit. Use explicit dated evidence and do not conflate import with publish.

## Continuation update — 2026-12-07 (Mathematics for AI)

Base main `f8dba1a49d523a24fb21d4b041ee6cdd32b3ed95`. The canonical route now includes discrete mathematics in this proposed branch; the old pending PR state is superseded. The planned course `mathematical-prerequisites` has 5 authored draft lessons in chapter 1 (10 locale bodies, 5 plot widgets/locale, 20 quiz items/locale, 15 cards/locale). It stays outside `courses/` and is not counted in the 399-course baseline above. Chapters 2–6 remain; next proposed ID `integer-and-rational-powers` after source verification. CI, independent review, promotion, CMS and public verification pending at commit creation. [Draft](../curriculum/drafts/mathematical-prerequisites/README.md) · [Track](../curriculum/tracks/mathematics-for-ai/README.md).

## Continuation update — 2026-12-07 (Mathematics for AI, chapter 2)

Parent PR #45 commit `373fdf675b3189b563c01fc737649a3ddd484da0`. Seven new draft lessons in mathematical-prerequisites ch2, cumulative 12 lessons in 2 of 6 planned chapters, 24 locale bodies. New batch: 7 plot widgets, 28 quiz items, 21 review cards per locale, 18 new glossary terms. Optional standalone Python lab. Next: ch3 `function-domain-range-and-notation`. No CMS/import/publish; no change to authored main course counts. Independent review and browser QA remain open. See [CH02 review](../curriculum/drafts/mathematical-prerequisites/review/CH02.md); CI evidence after commit will be recorded in PR.

## Continuation update — 2026-12-07 (Mathematics for AI, chapter 3)

Parent PR #45 commit `fc26c0098d4db5bacc634c91564ff0be2ba0feba`. Seven new draft lessons; cumulative 19 in 3/6 planned chapters, 38 locale bodies, 76 quizzes and 57 cards per locale, 19 plots per locale, 53 glossary terms. Chapter 3 has an optional standalone Python lab. Next: ch4 `angles-radians-and-unit-circle`. Existing Calculus review lessons retained. CI evidence follows in PR, browser/expert review and CMS release remain pending. [CH03 review](../curriculum/drafts/mathematical-prerequisites/review/CH03.md).

## Continuation update — 2026-12-07 (Mathematics for AI, chapter 4)

Parent PR #45 commit `f6641dc607b5939c89bd9e1c289e4a8105557b9f`. Seven new draft lessons; cumulative 26 in 4/6 planned chapters, 52 locale bodies, 104 quiz items and 78 cards per locale, 26 plots per locale, 77 glossary terms. Optional standalone Python lab. Next: ch5 `complex-numbers-and-arithmetic`. Existing course content unchanged. CI evidence follows in PR, browser/expert review and CMS release remain pending. [CH04 review](../curriculum/drafts/mathematical-prerequisites/review/CH04.md).

## Continuation update — 2026-12-07 (Mathematics for AI, chapter 5)

Parent PR #45 commit `9adcebb1d9604ac4c19422f32d01174a30b9d4d1`. Eight new draft lessons; cumulative 34 in 5/6 chapters, 68 locale bodies, 136 quiz items and 102 cards per locale, 34 plots per locale, 108 glossary terms. Standalone executable Python lab and guide. Next: ch6 `readiness-diagnostic-and-remediation`. CI for chapter 4 was not listed at this audit; do not inherit green status from chapter 3. Browser/expert review and CMS release remain pending. [CH05 review](../curriculum/drafts/mathematical-prerequisites/review/CH05.md).

## Continuation update — 2026-12-07 (Mathematics for AI, chapter 6)

Parent PR #45 commit `1e47d2b23c385c9b501403852b43cd362e686cb6`. Four new bilingual assessment lessons; cumulative 38 lessons in all six chapters, 76 locale bodies. 15 diagnostic + 15 exam questions, five targeted review and five capstone checks, plus two prediction checks per locale. Assessment map and project rubric; standalone capstone Python file. All authored draft; prior latest CI startup_failure (47900361938), new head verification required. No merge or CMS change. Next full-draft QA, then numerical methods. [CH06 review](../curriculum/drafts/mathematical-prerequisites/review/CH06.md).

## Continuation — Numerical methods chapter 1 (2026-12-07)
Parent 5d0f61de0e05c6aeeca2503e29815018bf48efd0; 6 bilingual draft lessons, 24 quizzes, 18 cards, 6 plots per locale, 20 glossary terms, standalone lab. Bridge structural audit: 38 lessons, 108 terms, no missing prerequisites/concepts/duplicate slugs. Release gates remain open. No promotion or CMS changes. Next numerical-methods chapter 2.

## Continuation — Numerical methods chapter 2 (2026-12-07)
Parent 7bc5aab7fc74c809aaeb2c392659e2b632c8905f. Six new bilingual lessons, cumulative 12 in 2/7 chapters; 24 quizzes, 18 cards, six plots per locale, 14 new terms, standalone lab. Next ch3. No publication or settings changes. Independent review and browser QA pending.

## Continuation — Numerical methods chapter 3 (2026-12-07)
Parent cb279267e8f6aaac667f175efbf826efcd7bd486. Eight new bilingual lessons, cumulative 20 in 3/7 chapters; 32 quizzes, 24 cards, seven widgets per locale, 23 new terms, standalone tested Python lab with pinned NumPy/SciPy. Next ch4. No publication or settings changes. Independent review and browser QA pending.

## Continuation — Numerical methods chapter 4 (2026-12-07)
Parent f524b2e5154f1cd1817c0268d8684f8305f2ac6b. Eight new bilingual lessons, cumulative 28 in 4/7 chapters; 32 quizzes, 24 cards, seven widgets per locale, 18 new terms, standalone tested Python lab with pinned NumPy/SciPy. Next ch5. No publication or settings changes. Independent review and browser QA pending.

## Continuation — Numerical methods chapter 5 (2026-12-07)
Parent 38e908695cc4e8f26c03351a04d6a674cb9c98de. Eight new bilingual lessons, cumulative 36 in 5/7 chapters; 32 quizzes, 24 cards, seven widgets per locale, 21 new terms, standalone tested Python lab with pinned NumPy/SciPy. Next ch6. No publication or settings changes. Independent review and browser QA pending.

## Continuation — Numerical methods chapter 6 (2026-12-08)
Parent 5ff65cdce4d5261bcf027079e6eec5bd266a37bb. Eight new bilingual lessons, cumulative 44 in 6/7 chapters; 32 quizzes, 24 cards, seven widgets per locale, 24 new terms, standalone tested Python lab with pinned NumPy/SciPy. Next ch7. No publication or settings changes. Independent review and browser QA pending.

## Continuation — Numerical methods final chapter (2026-12-08)
Parent 719ed1c4d3745995a56b33fc77d2d3ee98499481. Nine new bilingual lessons including capstone and cumulative exam; all seven chapters, 53 lessons, 2805 minutes, 222 quizzes, 47 widgets, 156 cards per locale, 146 terms. Full structural inventory checked. Standalone CPU lab tested; independent review, browser QA, native lab registration and release pending. Next Mathematical Optimization ch1. No operational change.

## Continuation — Mathematical Optimization ch1 (2026-12-09)
Parent 276c83c07bf54667565283daf858e8fadb80be2a. Seven original bilingual lessons (375 minutes), 28 quizzes, 6 plots, 21 cards per locale, 27 terms; independent CPU solver lab executed. Canonical prerequisites unchanged. Planned catalog status retained. Next ch2. No promotion or settings changes.

## Continuation — Mathematical Optimization ch2 (2026-12-09)
Parent ae4664813829f0a158e1e791cdc826eb3234c50d. Eight original bilingual lessons (450 minutes), 32 quizzes, 7 plots, 24 cards per locale, 27 glossary additions. 15 total lessons in two chapters. Lab executed on CPU. Advanced separation/conjugacy deferred to ch4; next ch3. No publication or operational changes.

## Continuation — Mathematical Optimization ch3 (2026-12-09)
Parent 36db76cc7199c3c7c597e093e6d3ba41930c6681. Eight bilingual lessons (460 min); 23 cumulative in 3/6 chapters, 32 new quizzes, seven plots and 24 cards per locale, 27 terms; standalone lab executed. Next ch4. No promotion or settings changes.

## Continuation — Optimization ch3 acceleration supplement (2026-12-09)
Parent 002c3fc1ba9b9f6892d6a583c8662204364f6516. One bilingual supplement, 60 min, 4 quizzes, 1 widget, 3 cards per locale, 3 new terms. Chapter 3 now 9 lessons, 520 min; course 24 lessons in 3/6 chapters. Supplemental CPU lab executed. Existing chapter and lab retained. No promotion or settings changes.

## Continuation — Mathematical Optimization ch4 (2026-12-09)
Parent 66228eabe5138a442f3f707d2b09a50af88798be. Nine original bilingual lessons (535 minutes), 36 quizzes, 8 plots, 27 cards per locale, 27 glossary additions. 33 total lessons in 4/6 chapters. CPU lab executed, KKT residuals checked. Next ch5. No publication or operational changes.

## Continuation — Mathematical Optimization ch5 (2026-12-09)
Parent 8af0a54488ef9c62a6076d788274175fc6bb3d4e. Ten original bilingual lessons (580 minutes), 40 quizzes, 9 plots, 30 cards per locale, 28 glossary additions. 43 total lessons in 5/6 chapters. CPU multiseed lab executed. Next ch6. No promotion or settings changes.

## Continuation — Mathematical Optimization ch6 (2026-12-09)
Parent 9b1adf85c3fc1ef8966ad07afae6a99259e14835. Nine original bilingual lessons (565 minutes), 50 quizzes, 6 plots, 24 cards per locale, 23 glossary additions. All six chapters draft-authored: 52 lessons, 3025 minutes, 222 quizzes, 44 plots, 153 cards per locale, 162 terms. CPU capstone executed; assessment map and structural audit recorded. Next Information Theory. No promotion or settings changes.

## Continuation — Information Theory ch1 (2026-12-09)
Parent 4d1e19e4fa39b132ccfb86ec17a080c0d4afe051. Six original bilingual lessons (325 minutes), 24 quizzes, 5 plots, 18 cards per locale, 16 glossary terms. Standard-library lab executed; statistical prerequisite headers checked. 1/6 chapters draft-authored. Next ch2. No promotion or settings changes.

## Continuation — Information Theory ch2 (2026-12-09)
Parent beb5dcf427338a45dab6cdd55c7d356702e53fa3. Seven original bilingual lessons (375 minutes), 28 quizzes, 6 plots, 21 cards per locale, 16 glossary additions. 13 total lessons in 2/6 chapters. CPU lab executed; next ch3. No promotion or settings changes.

## Continuation — Information Theory ch3 (2026-12-09)
Parent 9aa72a175eb260ee01269d5f62885664e452898e. Eight original bilingual lessons (455 minutes), 32 quizzes, 7 plots, 24 cards per locale, 23 glossary additions. 21 total lessons in 3/6 chapters. CPU lab executed; next ch4. No promotion or settings changes.

## Continuation — Information Theory ch4 (2026-12-09)
Parent 61cdc5fe960b5f6061de7e738eb9ae4712eef104. Eight original bilingual lessons (465 minutes), 32 quizzes, 7 plots, 24 cards per locale, 18 glossary additions. 29 total lessons in 4/6 chapters. CPU lab executed; next ch5. No promotion or settings changes.
