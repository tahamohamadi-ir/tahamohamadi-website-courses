# Scientific and educational audit — pass 2 (2026-12-06)

Reviewed the main worked-example solutions in English across all 71 lessons, 300 Persian quiz prompts and answer fields, and their English prompts/explanations, plus all 87 standalone English assessment questions and solutions and corresponding Persian assessments for Chapters 1–10. Chapter 11 Persian full comparison remains outstanding. This is AI-assisted editorial review, not independent human peer review.

## Findings and changes

- Ch4 Taylor error: exact theoretical bound is 1/3000. A six-place rounded-to-nearest value 0.000333 is not a certified upper bound; upward rounding gives 0.000334. Updated target and wording.
- Ch7 spring work: specify natural length, ideal linear spring and quasistatic external work.
- Ch8 segment: explicitly specify the affine parametrization instead of assuming it.
- Ch9 Euler: distinguish asymptotic convergence from monotonic decay.
- Ch10 disk flux: specify the horizontal plane rather than only "upward".
- Ch10 standalone assessment: distinguish cross-product normal, unit normal and area factor.
- Ch11 thermal model: specify initial temperature above ambient for the conclusion about approach from above.
- Added an answer reference file with 300 stable IDs and an automated regression test for answer values and bilingual question identity. The reference checks expected values, not the mathematical semantics of any future altered prompt.

No changes to lesson slugs or number of assessments. Remaining: full Persian worked-example and exposition copyedit; check exercise hints/solutions and visual correctness; independent expert review; CMS preview, accessible rendering and public release. The previous commit's CI and CMS dry run succeeded; this commit requires its own CI and preview.
