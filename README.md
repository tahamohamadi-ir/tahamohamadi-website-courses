# tahamohamadi.ir — course content

Bilingual (Persian / English) interactive courses for
<https://tahamohamadi.ir/fa/education/>, written in **LMD Bundle v2**.

| course | folder | chapters | lessons |
|---|---|---|---|
| Elementary Linear Algebra · جبر خطی مقدماتی | [`courses/elementary-linear-algebra`](courses/elementary-linear-algebra) | 14 | 73 |
| Cognitive Neuroscience · علوم اعصاب شناختی | [`courses/cognitive-neuroscience`](courses/cognitive-neuroscience) | 4 | 20 |
| English for IELTS · زبان انگلیسی برای آیلتس | [`courses/english-language`](courses/english-language) | 3 | 75 |

- **Linear algebra class sources and supplements:** see the [source coverage map](docs/LINEAR-ALGEBRA-CLASS-SOURCE-MAP.md).
- **English for IELTS:** see the [GFI, VFI and test-practice study route](courses/english-language/README.md).
- [Linear algebra for AI / مسیر جبر خطی برای هوش مصنوعی](docs/LINEAR-ALGEBRA-FOR-AI.md): prerequisites, study order, and readiness checks.
- **Writing or adding a lesson:** read [`AUTHORING.md`](AUTHORING.md) (full syntax, rules and template).
- **Using ChatGPT or another AI:** give it [`PROMPT.md`](PROMPT.md) and this repository.
- **Checking:** `pip install pyyaml` then `python scripts/lmdkit.py check`.
- **Building one file per course:** `python scripts/lmdkit.py build <course-slug>` → `dist/`.

The website's database stays the live source. This repository is where content is
written, reviewed and versioned; merged files are imported into the site.

---

## فارسی

محتوای دوره‌های تعاملی و دوزبانهٔ سایت. هر فصل یک فایل `.lmd` در
`courses/<دوره>/chapters/` است و واژه‌نامهٔ هر دوره در `glossary.lmd`.

- برای منابع کلاس جبر خطی و مطالب تکمیلی، [نقشهٔ پوشش منابع](docs/LINEAR-ALGEBRA-CLASS-SOURCE-MAP.md) را ببین.
- برای دورهٔ زبان انگلیسی برای آیلتس، [مسیر مطالعهٔ GFI، VFI و تمرین آزمون](courses/english-language/README.md) را ببین.
- برای نوشتن یا افزودن درس، [`AUTHORING.md`](AUTHORING.md) را بخوان.
- برای ساختن درس با ChatGPT، متن [`PROMPT.md`](PROMPT.md) را به آن بده.
- قبل از هر ادغام: `python scripts/lmdkit.py check`.
- متن را به زبان خودت بنویس؛ متن، مثال یا تمرین کتاب یا اسلاید را عیناً کپی نکن.
