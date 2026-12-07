# Discrete mathematics release gate

Content authoring complete: 67 lessons in 10 chapters; 134 locale bodies; 320 quizzes, 201 cards, 101 visual widgets, 106 written questions per locale; 261 bilingual terms, 10 lab scripts, 2 capstones. Source references and author-side chapter audits are maintained in this directory.

- [x] All planned slugs authored and bilingual source committed.
- [x] Written exam (100 marks) separate from automatic mini-check; bilingual project briefs and rubrics.
- [x] Reference computations passed initial CI on fd808226294a049f33fad614ed0384accdd55f12.
- [x] Previous complete baseline df77cb5: 59 tests and all 134 locale bodies passed.
- [x] Audit revision d858a15: 59 tests; 134/134 compiler bodies, 202 visual fences; zero content errors/warnings (runs 47798346924 and 47798336503).
- [ ] Independent human academic review (see [review packet](INDEPENDENT-REVIEW-PACKET.md)): inspect every chapter's definitions and proof assumptions, all 106 written question/key pairs, and stratified quiz sample; report corrections with slug, locale, question ID and reference. No approval inferred from automation.
- [ ] Authorized staff (see [registration procedure](CMS-REGISTRATION.md)) create FA/EN course pair slug discrete-mathematics in CMS, linked translations, accurate title and description. Existing dry run returns 404 until course exists. No credentials in Git or chat.
- [ ] Rerun PR dry run, verify new chapter and lesson counts, no unrelated course mutation, then merge through normal workflow.
- [ ] Authorized staff publish reviewed course and lesson pairs after checking gates; confirm actual sync/build results.
- [ ] Verify all 134 public lesson URLs, locale and RTL/LTR, navigation, KaTeX, light/dark, mobile/desktop, actual scene changes and exam behavior; record errors and screenshots. Compiler acceptance is not browser QA.
- [ ] Record immutable release SHA, review findings, actual public URLs, and errata procedure.

Authoring-stage reference: fd808226294a049f33fad614ed0384accdd55f12. Do not describe content as publicly available until actual URL checks pass.
