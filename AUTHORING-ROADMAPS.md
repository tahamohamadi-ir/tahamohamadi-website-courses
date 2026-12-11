# Writing a learning roadmap

A roadmap is a path through what to learn, in order, with each step linked to this site's courses, chapters and lessons. The full contract is `Docs/03-contracts/ROADMAP-V1.md` in the platform repo; this page is the short version for authors.

## Steps

1. List the lessons you can link to: `python scripts/roadmapkit.py lessons <course-slug>`.
2. Write `roadmaps/<slug>.yaml` (copy one of the existing files). The file name is the slug.
3. Check it: `python scripts/roadmapkit.py check <slug>`. Errors must be fixed. Warnings about planned courses are fine: those steps show "not on this site yet" until the course is published.
4. See what the site will get: `python scripts/roadmapkit.py json <slug>`.
5. Open a pull request. After merge, the sync workflow sends the file to the site as a **draft**. Publish it in the admin panel (Roadmaps) after reviewing the preview there.

## Rules

- **Node ids are permanent.** They are public anchors (`#n-<id>`) and readers' "I know this" marks are stored under them. Rename a label freely; never rename or reuse an id once published.
- **Link only to what exists.** Link a course, chapter or lesson by slug. Do not invent slugs; `check` rejects unknown ones.
- **Be honest about coverage.** If the site has nothing for a step, give it a short summary and up to three outside resources, or leave it as a planned course link. Do not link a loosely related lesson to make a step look covered.
- **Keep the two languages equivalent.** Every title, label and summary needs `fa` and `en`. Labels are at most 32 characters, so the map stays readable.
- **Order means something.** Core steps form the main line; `optional` steps sit beside it; a `choice` group (same `choice` id) means "pick one". Use `requires` only for a real prerequisite that the order does not already show, and only to earlier steps.
- **roadmap.sh and similar sites are references, not sources.** Use them as a checklist and list them under `reference`; write the stages and wording yourself.
- Keep a roadmap under about 40 steps. If it grows past that, split it and link the parts with `roadmap:` links.
