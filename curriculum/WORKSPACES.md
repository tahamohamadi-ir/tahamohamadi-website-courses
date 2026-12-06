# Course workspaces / محیط تألیف دوره‌ها

The catalog currently has 40 courses (3 authored, 37 planned). Statistics has an existing content draft; 36 other planned courses have authoring workspaces and 215 chapter planning folders. The latter counts describe the initial scaffold, not fixed limits.

- `planned-courses/<slug>/course-plan.json` is the canonical course/chapter plan.
- `planned-courses/<slug>/chapters/NN/chapter-plan.json` mirrors the chapter identity and holds future lesson specifications; `lessons/` holds future editorial lesson plans.
- `drafts/<slug>/chapters/` contains real LMD bundles, not dummy lessons. Labs, assessments, review and resources have separate directories.
- `courses/` is the synchronization boundary. Never publish a scaffold.
- On authoring, verify source sections, define real lesson titles and prerequisites, write LMD and only then create course.json. Keep chapter metadata synchronized with the canonical plan. Use `scripts/test_course_workspaces.py` via the existing unittest workflow.
- On promotion, review all gates, reconcile the catalog and paths, and retain version history. Neither a folder nor an authored draft implies live publication.
