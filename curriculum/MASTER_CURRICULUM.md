# Master Curriculum / برنامه جامع آموزش
     
## Mission / مأموریت
Independent bilingual learning resources for students, instructors, mentees, engineers and researchers. Convert study notes and engineering experience into original, inspectable learning material. This is not an accredited degree, an official university syllabus, or a claim of instructor endorsement.
    
منابع مستقل، دوزبانه و قابل ارجاع برای دانشجویان، استادان، افراد تحت منتورینگ، مهندسان و پژوهشگران؛ پیوند مبانی علمی، تمرین، پیاده‌سازی و پژوهش. این برنامه مدرک دانشگاهی یا تأیید رسمی استاد نیست.
    
## Architecture / معماری
- [Domains](domains.json) classify knowledge; [catalog](course-catalog.json) assigns one stable slug and primary domain per course. Cross-domain paths reuse courses.
- `courses/` is the LMD authoring and synchronization boundary. Only courses with actual content belong there. `curriculum/planned-courses/` contains planning-only chapter outlines; these must never be passed to the CMS importer.
- Prerequisites live in each catalog entry (course-level). Existing LMD `requires` remains course-local. Cross-course links are editorial metadata, not importer fields. A path is an ordered, prerequisite-complete sequence, not a degree.
- `project-tutorials/`, `laboratories/`, `knowledge-notes/`, `problem-sets/`, `resources/` and `mentoring-paths/` are planning and reference areas; publishable lessons are authored as LMD after CMS capability is confirmed.
- Existing published slugs and FA/EN URLs are immutable unless a tested migration and redirects are approved. Keep published content separate from authored, reviewed and planned states.
    
## Scope / دامنه
Existing courses are retained under their real slugs. Current authored counts are maintained in the root README and actual course manifests. Future courses have planning workspaces. References and precise section numbers must be verified before authoring; empty sources are intentional. Course-wide prerequisites may be relaxed for a learner who passes a diagnostic or follows a documented lesson-level route. Discrete Mathematics has 67 authored bilingual lessons in ten chapters; refer to its release checklist for publication status.
    
## Lifecycle / چرخه
1. Define audience, observable outcomes, boundaries and prerequisites.
2. Verify authoritative sources and source edition; map each chapter.
3. Outline lessons, allocate exercises and practical work, then author original FA/EN LMD.
4. Review science, language, accessibility, licensing and reproducibility; run CI and full CMS dry run.
5. Review rendered draft, publish both locales, verify URLs and log the release. Retain errata and version history.
    
## Acceptance / معیار پذیرش
Follow [AUTHORING](../AUTHORING.md), [quality gates](../standards/QUALITY-GATES.md), [citation and rights](../standards/CITATION-AND-RIGHTS.md), [accessibility](../standards/ACCESSIBILITY.md) and [teacher and mentoring guide](../standards/TEACHING-AND-MENTORING.md). A green check is not independent scientific peer review or verification of live deployment. Do not label a planned course as available.
    
## Priorities / اولویت
Maintain authored courses first. The [Mathematics for AI track](tracks/mathematics-for-ai/README.md) defines the next mathematics sequence; Python and signal processing, sensing, robotics and control remain linked paths. Other tracks remain available independently. Project priorities reflect technical learning goals, not a confirmed industrial research assignment.

## Authoring workspaces

See [WORKSPACES.md](WORKSPACES.md) for course and chapter directories, editorial lesson planning, and publication boundaries. Initial scaffolds cover 36 future courses and 215 chapters. The Statistics and Probability course has its own authored course folder.
