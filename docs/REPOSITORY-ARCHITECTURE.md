# Repository architecture / معماری مخزن آموزش

Status: additive architecture, no migration of published content.

| Directory | Responsibility |
|---|---|
| courses/<slug>/ | Authoritative LMD source synchronized by existing importer |
| curriculum/course-catalog.json | Single course identity, prerequisites and status registry |
| curriculum/planned-courses/<slug>/ | Canonical future course plan and chapter/lesson specs |
| curriculum/drafts/<slug>/ | Unpublished authoring workspace |
| curriculum/learning-paths/ | Ordered reusable courses, validated prerequisites |
| curriculum/tracks/ | Cross-course scope, source mapping, ownership, pending integration |
| laboratories/ | Shared lab contract, catalog, reproducible reference code |
| courses/<slug>/labs/ | Course-local labs; do not move existing assets |
| standards/ | Authoring, scientific, accessibility, licensing and release gates |
| scripts/ | Validation/build/sync tooling and tests |
| docs/ | Architectural decisions and audit documentation |

## Deployment boundary
The course repository owns content, tests and lab metadata, not frontend runtime. The public frontend owns UI and JS/SVG/Python runtime; backend/admin own validated schema, permissions, draft publication and snapshots. Do not add a new LMD fence until the shared widget contract, backend and frontend support it. Do not rename or move existing courses, lesson slugs or files referenced by released versions. Do not copy runtime WASM, wheel archives or private data into the content repository.

## Publication
Current sync workflow triggers only on courses/**. Planning and lab-contract changes alone must not trigger CMS imports. Course data remain versioned in Git; live publication remains controlled by existing CMS. Discrete Mathematics PR #40 stays separate. Rebase or reconcile catalog additions without discarding either branch after merge.
