# Independent university review — calculus (request, not approval)

Version: [0515a938](https://github.com/tahamohamadi-ir/tahamohamadi-website-courses/commit/0515a9386d755e6316e9532727169c7ef8574ab9), 6 December 2026.
Course author: Taha Mohammadi. Reviewer must be a human subject specialist independent of the authoring and previous AI-assisted review. No reviewer has accepted or signed this request yet.

## Scope and evidence
- 71 lessons in 11 chapters, both languages, source bundle in courses/calculus/chapters.
- Read [source map](SOURCE-MAP.md), [course README](../README.md), [written questions/solutions](../assessments/README.md), [labs](../labs/README.md), [QA](RELEASE-QA.md), and audits 01–06.
- Evaluate the published pages if available; evaluate source text if not. Report which version, language, lesson and sections were actually reviewed.
- Sources OpenStax Calculus 1–3, MIT OCW 18.01SC and 18.02SC, with Stewart and Stanford as topic map only. These references do not imply endorsement or academic equivalence.
- Priority scientific checks: domain/limit and epsilon-delta; Rolle/Cauchy/MVT/L'Hôpital hypotheses; FTC and numerical quadrature bounds; series/Taylor error and endpoint tests; differentiability vs partial existence and Jacobian; Hessian and constrained optimization; area/volume/length/work and multiplicity; parametric/polar geometry, curvature/torsion; ODE existence, uniqueness, stability and numerical convergence; orientation, parametrization and Green/Stokes/Gauss hypotheses; written exam and synthetic project assumptions.
- Recompute selected worked answers independently without the existing key first. Check key and feedback against calculations. Audit bilingual mathematical equivalence; flag untranslated or ambiguous terminology, not merely style preferences.

## Suggested review protocol
Pass A: choose 2–3 lessons from each chapter including high-risk proofs. A sample is not a full review; list exact slugs. Pass B: independently check all 87 written questions and a stratified sample of 300 quiz items; specify sample size and selection. Pass C: compare translations and inspect representative diagrams, edge cases and labs. Pass D: recheck corrections at a new commit. If unable to cover all lessons, explicitly state exclusions.

## Return form
Reviewer name, degree/position, institution, expertise, relationship/conflicts, review date, reviewed commit, languages, reviewed slugs, assessment sample, source references.

For every finding: ID | lesson slug | locale | section | severity (blocker/major/minor) | quoted or paraphrased claim | independent reasoning/reference | proposed correction | status | recheck commit.

Decision (select only after actual review): not ready / revisions required / acceptable for stated scope / unable to assess. This is not accreditation, certification or institutional endorsement.

## Release gate
The author's AI-assisted checks and CI do not replace independent review. The author should log findings and resolve blockers/major errors before claiming reviewed status. A reviewer signature, date, scope and explicit consent are required before attributing approval. No contact has yet been made.
