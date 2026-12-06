# Calculus release

This release contains 51 bilingual lessons across seven chapters, including all 44 core lessons. The expanded course plan covers 71 lessons in eleven chapters; Chapters 8–11 remain planned.

| Check | Evidence |
|---|---|
| Draft repository checks | [Curriculum, LMD and numerical CI](https://github.com/tahamohamadi-ir/tahamohamadi-website-courses/actions/runs/47669755676) passed. |
| CMS rehearsal | Local checker accepted seven chapters and 51 lessons. A dry run wrote no rows; an isolated import created 102 localized lesson drafts and 14 localized chapter rows. A second preview reported no changes. |
| Compiler review | Standardized the bilingual Jacobian domain and codomain notation to prevent the inline parser from treating it as a directive. |
| Production | Register both course records, pass the sync preview, publish in the CMS and verify both public routes. |
| Editorial follow-up | Independent subject-matter review and comprehensive cumulative assessment remain pending. |

OpenStax and MIT OCW are the mathematical references. Stewart and Stanford inform topic coverage. See the [source map](SOURCE-MAP.md). The seven bilingual chapter checks, the Python labs and the synthetic capstone accompany these chapters.

## Proposed Chapter 8 update

Five supplemental lessons bring the proposed source bundle to 56 of 71 lessons in eight chapters, with 224 in-lesson quiz items per locale, 56 separate assessment questions per locale and 197 glossary terms. Prior rehearsal above covered 51 lessons only; do not treat it as acceptance of Chapter 8. This update requires repository CI, CMS dry run, actual visual/mobile checks and controlled publication. Component plots are not 3D views. Independent scientific review remains pending; conic sections and full derivation of torsion remain additional scope.

## Proposed Chapter 9 update

Six supplemental ODE lessons bring proposed source to 62 of 71 lessons in nine chapters; 248 quiz items and 62 standalone chapter assessment questions per locale; 225 glossary entries. Numerical tests check analytic references, observed convergence and stability counterexamples. Introductory ODE coverage, not comprehensive differential equations/control theory. Prior CMS rehearsal covered earlier snapshots only. New CI, CMS dry run, browser rendering and controlled publication remain required.

## Proposed Chapter 10 update

Five supplemental lessons bring proposed source to 67 of 71 lessons in ten chapters; 268 quiz items and 67 standalone chapter assessment questions per locale; 240 glossary entries. Chapter 9 CI and CMS dry run passed (47673827817, 47673827937). Chapter 10 lab compares direct integrals against analytic references, including orientation reversal. Classical proofs cover regular patches/simple solids and finite partitions only. New CI, CMS dry run, browser rendering and controlled publication remain required. Independent scientific review pending.

## Proposed Chapter 11 update

71/71 source lessons; 284 in-lesson quiz items and 87 standalone exam items per locale, 213 review cards, 71 plot scenes plus existing diagrams. New lab and rubrics; independent review, CI, CMS dry run, browser rendering and publication remain required.

## Editorial pass 1

Read main definition/method sections of all 71 lessons in English (69 definitions, two vector-calculus proofs); focused bilingual edits in Chapters 2, 8, 11. Added 16 diagnostic items to reach 20 (two per chapter), balanced cumulative exam (two per chapter), detailed solutions and separate optional practice. All 71 lesson slugs retained. Full quiz-by-quiz, Persian prose and rendering audits still pending; this is not independent peer review. New source counts: 300 in-lesson quiz items per locale, 87 scored standalone questions, plus four optional extension problems. Prior Chapter 11 CI and CMS dry run passed before these changes; rerun required.

## Editorial pass 2

Reviewed 71 principal English worked examples, all 300 bilingual quiz prompts and expected answers, and 87 English standalone assessment pairs; Persian Chapters 1–10 assessment pairs also reviewed. Added answer-key regression test and targeted precision edits. See [audit](SCIENTIFIC-AUDIT-02.md). Independent expert review, complete Persian worked-example copyedit, rendering and public release remain pending.

## Editorial pass 3

Source inventory corrected: before pass 3, 71 plot scenes plus 1 planes3d scene = 72, not 74. After pass 3: 73 plots, 3 planes3d and 2 matrix2d scenes = 78 per locale. Reviewed 71 Persian main worked examples, all Persian practice hints/solutions and visual configurations; focused wording, precision and visualization edits. Native browser rendering, full narrative copyedit and independent review remain pending. See [audit](SCIENTIFIC-AUDIT-03.md).

## Editorial pass 4

Pass 3 CI and CMS dry run passed (47679242819, 47679242821). Added seven expression-driven native scenes, bringing source inventory to 85 per locale (73 plots, 3 planes3d, 2 matrix2d, 7 scene). No new frontend/API widget type required. Browser/staging acceptance remains mandatory; see [visual audit](SCIENTIFIC-AUDIT-04.md).

## Editorial pass 6

Prior pass CI and CMS dry run both passed (47681385939, 47681385931). Added Cauchy mean value theorem derivation as explicit prerequisite for L’Hôpital, clarified select mathematical terminology, added source-math delimiter/brace checks, and strengthened release acceptance harness. Latest source requires fresh CI and CMS preview. Browser execution, independent review, approval/merge and publication remain pending.
