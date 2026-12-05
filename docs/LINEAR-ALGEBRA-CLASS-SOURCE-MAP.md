# Linear algebra class-source map / نقشهٔ منابع کلاس جبر خطی

## Scope / دامنه

This is a topic-level comparison of three accessible copies of M. M. Pedram's Mathematics of Learning handouts. Page numbers refer to the PDF pages, not slide numbers. The local Class source folder has not been inventoried from these copies. This map does not assert an exact slide-by-slide equivalent, an official ICSS syllabus, or instructor endorsement. The source PDFs and their illustrations are not redistributed here.

این نقشه بر اساس سه نسخهٔ در دسترس از جزوه‌های دکتر میرمحسن پدرام تنظیم شده است. شماره‌ها صفحهٔ PDF هستند، نه شمارهٔ چاپ‌شدهٔ اسلاید. فهرست کامل پوشهٔ محلی از این نسخه‌ها قابل تعیین نیست. این صفحه تطبیق موضوعی است، نه ادعای پوشش عین مثال‌ها یا تأیید رسمی درس‌ها. فایل و تصویر جزوه‌ها در مخزن قرار نمی‌گیرد.

| Source / منبع | PDF pages | Topics / موضوع | Existing lessons / درس‌های موجود |
| --- | ---: | --- | --- |
| 01 · Field, Vector Space (49 pp.) | 1–6 | Overview and references / معرفی و منابع | Roadmap only; grading and administrative slides are not course lessons. |
| 01 | 7–15 | Functionals, limits of finite-dimensional intuition, Banach and Hilbert context / تابعی و زمینهٔ تحلیل تابعی | [Functions and completeness](../courses/elementary-linear-algebra/chapters/00-ch0.lmd), `functions-and-completeness`; topology and biographies are background, not separate lessons. |
| 01 | 16–19 | Fields and their operations / میدان و عملیات | [Chapter 0](../courses/elementary-linear-algebra/chapters/00-ch0.lmd), `number-fields` |
| 01 | 20–27 | Order, bounds, supremum and infimum / ترتیب و کران‌ها | Chapter 0, `bounds-sup-inf`; distinguishes the ambient field from its completion. |
| 01 | 28–49 | Vector-space axioms, coordinate, function, polynomial and matrix examples / فضاهای برداری و مثال‌ها | [Chapter 4](../courses/elementary-linear-algebra/chapters/04-ch4.lmd), `vectors-in-rn`, `vector-spaces` |
| 02 · Independence, Bases (57 pp.) | 2–11 | Subspace test and intersections / آزمون زیرفضا و اشتراک | Chapter 4, `subspaces`, `subspace-sums-and-intersections` |
| 02 | 12–30 | Linear combinations, span, generators / ترکیب خطی و مولد | Chapter 4, `linear-combinations`, `span-and-generators` |
| 02 | 26–36 | Dependence and independence criteria / استقلال و وابستگی | Chapter 4, `linear-independence` |
| 02 | 37–48, 51–57 | Bases, uniqueness of coordinates, dimension and intersection examples / پایه، یکتایی مختصات، بُعد و اشتراک | Chapter 4, `bases-coordinates-dimension`, `subspace-sums-and-intersections` |
| 02 | 49–50 | Wronskian as an independence test / ورونسکیان | Chapter 4, `wronskian-and-function-bases` |
| 03 · Inner Product Spaces (46 pp., two slides per PDF page) | 1–7 | Inner-product axioms, conjugation, vector and function examples / اصول ضرب داخلی، مزدوج و مثال‌ها | [Chapter 5](../courses/elementary-linear-algebra/chapters/05-ch5.lmd), `inner-product-axioms`, `inner-product-on-functions` |
| 03 | 8–14 | Gram matrix, orthogonality, polynomial and trigonometric examples / ماتریس گرم، تعامد و مثال‌ها | Chapter 5, `gram-matrix`, `orthogonality-and-orthogonal-bases`, `trigonometric-basis` |
| 03 | 15–18 | Positive-definite matrix representation / نمایش ماتریسی مثبت معین | Chapter 5, `positive-definite-inner-products` |
| 03 | 19–26 | Norm, Cauchy–Schwarz, angle, orthonormal coordinates and triangle inequality / نرم، کوشی–شوارتز، زاویه و مختصات | Chapter 5, `norm-cauchy-angle`, `orthogonal-coordinates` |
| 03 | 27–29 | Orthogonal projection onto a line and distance / تصویر روی خط و فاصله | [Chapter 6](../courses/elementary-linear-algebra/chapters/06-ch6.lmd), `projection-onto-line` |
| 03 | 30–36 | Gram–Schmidt with span preservation / گرام–اشمیت و حفظ پوش خطی | Chapter 6, `gram-schmidt` |
| 03 | 37–42 | Direct sum and orthogonal complement / مجموع مستقیم و مکمل متعامد | Chapters 4 and 6, `subspace-sums-and-intersections`, `orthogonal-complements` |
| 03 | 43–46 | Projection onto a subspace and nearest-point proof / تصویر روی زیرفضا و اثبات کمینه | Chapter 6, `projection-onto-subspace` |

## Independent additions / مطالب تکمیلی مستقل

- **Bridge prerequisites / پیش‌نیازهای رابط.** Linear systems, matrix operations and determinants (chapters 1–3) are supporting study material; cite Larson where used. A reference elsewhere in the handouts does not make these chapters slide-equivalent.
- **Further study / ادامهٔ تألیفی.** Chapters 7–12 add probability and calculus prerequisites, modelling, spectral methods, numerical fitting, signal processing and optimization. Their sources, exercises and applications are recorded per lesson. The repeat-eigenvalue case in 9.1 is an original teaching addition, not a reconstruction of a class slide.
- **Next original lab / آزمایشگاه تألیفی بعدی.** Compare unstable inversion and truncated SVD on a small synthetic system: state the perturbation, choose a singular-value threshold, report residual and reconstruction error, and explain the trade-off. Link to existing SVD and pseudoinverse lessons rather than repeating their definitions. Label the data synthetic and include both languages and a checkable answer. This is a proposed next addition, not a published lesson.

## Extending this map / افزودن منبع

1. Inspect the new source's title/version and page count. Use page ranges to tie concepts to an existing lesson slug; do not infer coverage from a filename or title page.
2. Distinguish **mapped topic**, **needs additional coverage**, or **original supplement**. Extend an existing lesson before adding a duplicate. Preserve published slugs and existing question IDs.
3. Write fresh explanations, figures and exercises, verify the mathematics, keep bilingual structure aligned, then run `python scripts/lmdkit.py check` and the website dry run. The public repository should not contain classroom PDF files, imported slide images, or personal storage paths.

برای افزودن فایل تازه، اول نسخه و صفحه‌بندی را بررسی کن؛ بعد هر موضوع را به درس فعلی، خلأ محتوایی یا مطلب تکمیلی نسبت بده. مطلب تکراری نساز و مثال و توضیح را تازه تألیف کن. شناسه‌های منتشرشده ثابت بمانند و نسخهٔ فارسی و انگلیسی با هم آزموده شوند.
