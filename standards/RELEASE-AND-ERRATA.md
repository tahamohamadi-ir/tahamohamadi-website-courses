# Release and errata / انتشار و اصلاح

## Release workflow

1. Keep published lesson slugs immutable and versions linked to Git commits with dated review/changelog entries.
2. Author and revise in Git; run local checks (`lmdkit.py check`, `check_curriculum.py`, `check_pylab.py`, `quality_audit.py --strict` on modified chapters, and `unittest discover`).
3. Open a pull request and inspect the `sync to site` dry-run job summary (which runs the full backend validator and linter). Merge to `main` only when the full check passes with zero errors and zero unreviewed warnings.
4. On merge to `main`, new lessons arrive on the site as **drafts** (requiring explicit owner publish in the admin), while already-live lessons take the updated text and republish.
5. After publication, verify the live URLs in both `fa` and `en` (mobile and desktop, light and dark themes, interactive widgets, and formulas).

## Errata and removals

- For a wrong grading key, mathematical error, broken widget, or safety-critical defect, record a GitHub issue with lesson slug, locale, commit/version, reproduction steps, and proposed fix; prioritize repair, add a regression test or verified recomputation, and note the corrected version.
- Never include personal or private learner data in an issue.
- Report removed lessons for manual unpublishing per the sync contract (`sync to site` does not auto-delete published lessons). Keep previous versions inspectable via Git commit links.
