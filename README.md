# tahamohamadi.ir — course content

Bilingual (Persian / English) interactive courses for
<https://tahamohamadi.ir/fa/education/>, written in **LMD Bundle v2**.

[فهرست دوزبانهٔ درس‌ها بر اساس موضوع · Browse lessons by subject](curriculum/LESSONS.md)

| course | folder | chapters | lessons |
|---|---|---|---|
| Mathematical Prerequisites · پیش‌نیازهای ریاضی | [`courses/mathematical-prerequisites`](courses/mathematical-prerequisites) | 6 | 38 |
| Elementary Linear Algebra · جبر خطی مقدماتی | [`courses/elementary-linear-algebra`](courses/elementary-linear-algebra) | 14 | 73 |
| Calculus · حساب دیفرانسیل و انتگرال | [`courses/calculus`](courses/calculus) | 11 | 71 |
| Discrete Mathematics · ریاضیات گسسته | [`courses/discrete-mathematics`](courses/discrete-mathematics) | 10 | 67 |
| Statistics and Probability · آمار و احتمال | [`courses/statistics-and-probability`](courses/statistics-and-probability) | 18 | 93 |
| Mathematical Optimization · بهینه‌سازی ریاضی | [`courses/mathematical-optimization`](courses/mathematical-optimization) | 6 | 52 |
| Numerical Methods · محاسبات عددی | [`courses/numerical-methods`](courses/numerical-methods) | 7 | 53 |
| Information Theory · نظریهٔ اطلاعات *(rolling edition: Ch. 5)* | [`courses/information-theory`](courses/information-theory) | 1 | 8 |
| Cognitive Neuroscience · علوم اعصاب شناختی | [`courses/cognitive-neuroscience`](courses/cognitive-neuroscience) | 4 | 20 |
| English for IELTS · زبان انگلیسی برای آیلتس | [`courses/english-language`](courses/english-language) | 3 | 75 |

Total authored boundary: **10 courses, 80 chapters, 550 bilingual lessons**.

- **Linear algebra class sources and supplements:** see the [source coverage map](docs/LINEAR-ALGEBRA-CLASS-SOURCE-MAP.md).
- **English for IELTS:** see the [GFI, VFI and test-practice study route](courses/english-language/README.md).
- [Linear algebra for AI / مسیر جبر خطی برای هوش مصنوعی](docs/LINEAR-ALGEBRA-FOR-AI.md): prerequisites, study order, and readiness checks.
- **Writing or improving a lesson:** read [`AUTHORING.md`](AUTHORING.md) (full syntax, widgets, humanized prose standard, and pedagogy template).
- **Using an AI assistant:** give it [`PROMPT.md`](PROMPT.md) and this repository.
- **Checking syntax, curriculum, labs, and editorial quality:**
  - `pip install pyyaml`
  - `python scripts/lmdkit.py check`
  - `python scripts/check_curriculum.py`
  - `python scripts/check_pylab.py`
  - `python scripts/quality_audit.py courses/<course-slug> --verbose`
- **Building one file per course:** `python scripts/lmdkit.py build <course-slug>` → `dist/`.

## Curriculum and educational standards

- [Repository architecture](docs/REPOSITORY-ARCHITECTURE.md) · [Mathematics for AI track](curriculum/tracks/mathematics-for-ai/README.md) · [Python lab architecture](laboratories/README.md).
- [Master Curriculum](curriculum/MASTER_CURRICULUM.md) · [course catalog](curriculum/course-catalog.json) · [learning paths](curriculum/learning-paths/) · [baseline audit](docs/CURRICULUM-BASELINE-AUDIT.md).
- [Scientific and editorial quality gates](standards/QUALITY-GATES.md) · [citation and rights](standards/CITATION-AND-RIGHTS.md) · [accessibility](standards/ACCESSIBILITY.md) · [teaching and mentoring](standards/TEACHING-AND-MENTORING.md) · [release and errata](standards/RELEASE-AND-ERRATA.md).
- Planned course folders live under `curriculum/planned-courses/`, outside the synchronization boundary. Run `python scripts/check_curriculum.py` and `python -m unittest discover -s scripts -p 'test_*.py'` before merging.

[Statistics and Probability](courses/statistics-and-probability/README.md) contains 18 chapters (core probability/inference, applied/engineering/cognitive supplements, and three independent software labs for SPSS, Python, and R). The [release checklist](courses/statistics-and-probability/RELEASE-CHECKLIST.md) tracks CMS registration and publication.

The website's database stays the live source. This repository is where content is
written, reviewed and versioned; merged files are imported into the site.

---

## فارسی

[فهرست فصل‌ها و درس‌ها به تفکیک موضوع](curriculum/LESSONS.md) · [طرح دوره‌های آینده](curriculum/LESSONS.md#planned)

محتوای دوره‌های تعاملی و دوزبانهٔ سایت (**۱۰ دوره، ۸۰ فصل، ۵۵۰ درس**). هر فصل یک فایل `.lmd` در
`courses/<دوره>/chapters/` است و واژه‌نامهٔ هر دوره در `glossary.lmd` (یا `resources/glossary.lmd`) قرار دارد.

- برای منابع کلاس جبر خطی و مطالب تکمیلی، [نقشهٔ پوشش منابع](docs/LINEAR-ALGEBRA-CLASS-SOURCE-MAP.md) را ببین.
- برای دورهٔ زبان انگلیسی برای آیلتس، [مسیر مطالعهٔ GFI، VFI و تمرین آزمون](courses/english-language/README.md) را ببین.
- برای نوشتن یا ارتقای درس، [`AUTHORING.md`](AUTHORING.md) را کامل بخوان.
- برای تألیف یا بازنویسی با کمک هوش مصنوعی، متن [`PROMPT.md`](PROMPT.md) را در اختیار آن بگذار.
- پیش از هر ادغام: `python scripts/lmdkit.py check`، `python scripts/quality_audit.py <path> --strict` و `python -m unittest discover -s scripts -p 'test_*.py'`.
- متن را به زبان خودت و با نثر انسانی و روان بنویس؛ متن، مثال یا تمرین کتاب یا اسلاید را عیناً کپی نکن.

[Future course authoring workspaces](curriculum/WORKSPACES.md): 35 planned courses. The 41 workspaces include six retained plans for authored courses.

Course sync sends the bilingual title and description, level and source fields from course.json together with the bundle. Update the manifest for editorial changes. Pull requests dry-run the same payload. Omitted source authors and edition clear those values. Course lifecycle remains in the CMS.
