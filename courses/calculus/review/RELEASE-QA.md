# Calculus release QA — 2026-12-06

Baseline: 0e30078a92ef152cc0142d914075e5e15607beb0. Latest completed CI 47681385939 (41 tests) and CMS dry run 47681385931 passed. The latter reports 39 changed lessons and 20 new drafts. Earlier baseline: 4c23c3b568ddf704e25ec1013d55c0bbd4f02bcf. CI 47680751286 passed (39 tests); CMS dry run 47680751317 returned HTTP 200 for calculus and all other course bundles. The calculus preview reported 35 changed lessons and 20 new drafts, not 20 published lessons. No database rows written by dry run.

## Learner access
- Each chapter's final lesson links the matching-language written question paper and key, Python source and lab instructions. Chapter 6 and 11 also link rubrics. Links are pinned to the reviewed public Git commit (4c23c3b568ddf704e25ec1013d55c0bbd4f02bcf); changing an assessment or lab requires updating its link and rerunning tests.
- The cumulative exam lesson now embeds the 20 canonical question statements, before the four post-exam mini-check items, with the key linked separately. Manual assessment is 100 points; native mini-check scoring is distinct. This is not a secure/proctored exam. Answer keys remain publicly accessible by design.
- 71 lesson slugs, 300 interactive quiz items, 87 written questions and 85 visual scenes per locale retained.

## Required release sequence
1. Latest PR CI and full CMS dry run succeed; inspect changed/new/removed lesson lists. Review release scope, no unintended removals. Independent human review remains open.
2. Merge only after approval. Main sync writes changes to existing live lessons and creates new lessons as drafts. Publish the 20 new drafts in both locales via authorized CMS workflow; verify the new chapters and course records. A static frontend rebuild may be required.
3. Run the local browser QA script from the public frontend checkout (requires its installed Playwright and Chromium). It checks all 142 URLs via HTTP, then representative interactive pages in Persian and English, all four independent mobile/desktop × light/dark combinations (verify resolved theme), reduced motion, native controls and actual SVG redraw, no-JS still SVG, and saves evidence. A failed check blocks signoff. It does not certify WCAG or verify every visual/translation.
4. Manually inspect screenshots, screen reader reading order, RTL/LTR mathematical layout, theme switching and contrast, citation, exam links, progress, keyboard navigation, reduced motion and responsive zoom. Record independent scientific reviewer and actual publication timestamp.
5. On defect, correct via PR and recheck. For wrong answers prioritize errata; avoid blind rollback or duplicate imports.

PowerShell from local frontend repository:
```powershell
$env:LX_SITE_URL = 'https://tahamohamadi.ir'
node 'D:\path\to\tahamohamadi-website-courses\scripts\qa_calculus_release.mjs'
```

Replace the example path with the actual course checkout. Use a staging URL if available and run again on production after publishing. The script writes local QA evidence, does not alter CMS or deploy, and is not executed by the source-only GitHub CI.

## Acceptance matrix

The harness expects 142 identity-checked HTTP responses and 74 browser cases (9 representative lessons × 2 locales × 4 viewport/theme combinations, plus 2 no-JS cases). Run from the frontend checkout after dependencies and Chromium are installed. Browser results and screenshots must be inspected; not a WCAG certification. The `data-theme` contract is taken from the public frontend `BaseLayout.astro`. A missing required slider or missing redraw is a failure, not a skipped check.
