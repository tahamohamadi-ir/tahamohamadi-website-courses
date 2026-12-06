# Curriculum registry / ثبت برنامه آموزشی

Start with [Master Curriculum](MASTER_CURRICULUM.md), [course catalog](course-catalog.json), [domains](domains.json) and [learning paths](learning-paths/). Each planning folder contains a bilingual chapter-level outline; no placeholder LMD is deployed. Run `python scripts/check_curriculum.py` from the repository root. Move a plan into `courses/` only when actual content exists, then update catalog status and path in the same PR. Do not introduce importer fields or change a published slug without checking the site contract.
