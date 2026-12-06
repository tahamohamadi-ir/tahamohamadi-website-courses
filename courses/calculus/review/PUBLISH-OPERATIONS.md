# Calculus publication operations

Baseline 0515a9386d755e6316e9532727169c7ef8574ab9. Main sync 47687386779 succeeded; 42 localized existing live lessons republished and 20 new lesson pairs imported as drafts. Main CI 47687386883 passed.

Backend contract: apps/api/admin_api.py, apps/api/admin_learning.py, apps/api/admin_content.py and apps/content/learning_import.py in TahaMohammadi-platform-backEnd. The scoped sync bearer cannot publish new drafts. Admin pair publication uses authenticated staff session, verified TOTP and CSRF, plus lifecycle/approval rules. Do not copy tokens to GitHub or disable checks.

The accompanying PowerShell script uses the official admin API and prompts locally; defaults to a read-only content preview after login. Inspect the 20 exact pairs before running with -Publish. The script does not check off review flags. A failed gate stops execution; prior successful pairs remain published. Re-run safely to inspect remaining status. Publishing CMS rows does not confirm the static frontend rebuild.

QA branch runs public-only GitHub Actions, no credentials. Check all 142 URLs and representative pages. Missing public pages block browser checks for those pages and count as failures. After publishing and production rebuild, run QA again. Review artifacts and manually inspect accessibility, formulas and visuals.

Independent review packet is a request for a human specialist, not an actual review or approval.
