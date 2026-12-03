# tahamohammadi.ir — course content

Bilingual (Persian / English) interactive courses for
<https://tahamohammadi.ir/fa/education/>, written in **LMD Bundle v2**.

| course | folder | chapters | lessons |
|---|---|---|---|
| Elementary Linear Algebra · جبر خطی مقدماتی | [`courses/elementary-linear-algebra`](courses/elementary-linear-algebra) | 13 | 67 |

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

- برای نوشتن یا افزودن درس، [`AUTHORING.md`](AUTHORING.md) را بخوان.
- برای ساختن درس با ChatGPT، متن [`PROMPT.md`](PROMPT.md) را به آن بده.
- قبل از هر ادغام: `python scripts/lmdkit.py check`.
- متن را به زبان خودت بنویس؛ متن، مثال یا تمرین کتاب یا اسلاید را عیناً کپی نکن.
