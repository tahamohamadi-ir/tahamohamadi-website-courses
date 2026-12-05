# بازبینی علمی و ویرایشی جبر خطی / Linear algebra editorial audit

**دامنه / Scope:** ۱۴ فصل، ۷۳ درس فارسی‌ـ‌انگلیسی، ۳۱۲ سؤال با تصحیح خودکار، و واژه‌نامهٔ دوره. تعریف‌ها، فرض‌های قضایا، نمونه‌ها و سؤال‌ها بر حسب فصل مرور شدند. مثال‌های حساس به فرض‌ها جداگانه محاسبه شدند. بررسی خودکار ساختار دوزبانه و نوع کلیدها با اثبات ریاضی همهٔ قضایا یا مشاهدهٔ تک‌تک ویجت‌ها یکی نیست.

All 14 chapters and 73 bilingual lessons were included in the editorial pass. The local checker validates all 312 grading keys and language structure; selected mathematical examples were independently recomputed. These checks do not replace formal proof verification or a visual and accessibility audit of every widget.

| فصل | What changed / نکتهٔ بازبینی |
|---|---|
| 0. Prerequisites | State integrability for the odd-function cancellation rule / شرط انتگرال‌پذیری برای حذف تابع فرد. |
| 1. Systems | A zero row alone does not imply free variables; illustrate a redundant equation in a uniquely solvable system / تشخیص متغیر آزاد از ستون بدون محور، پس از بررسی سازگاری. |
| 2. Matrices | Specify the sign convention for multipliers stored in L / قرارداد صریح ضریب حذف در LU. |
| 3. Determinants | Make orientation distinct from unsigned area / تمایز جهت‌گیری و مساحت بدون علامت. |
| 4. Vector spaces | Distinguish square and rectangular basis matrices, state finite dimension, explain the Wronskian converse for shared ODEs / مختصات زیرفضا، فرمول بُعد و شرط ورونسکی روشن‌تر شدند. |
| 5. Inner products | Qualify Gram conditioning; include the zero-vector case of the Cauchy–Schwarz equality condition / شرط رتبهٔ ستونی و حالت بردار صفر. |
| 6. Projection | Qualify the double complement in the infinite-dimensional setting / تفکیک نتیجهٔ متناهی‌بُعد از فرض‌های فضای هیلبرت. |
| 7. Supporting math | Distinguish differentiability from mere existence of partial derivatives / مشتق جهتی بر واحد طول و شرط مشتق‌پذیری. |
| 8. Modeling | State row and column Markov conventions with equations, not ambiguous direction words / قرارداد سطری و ستونی مارکوف. |
| 9. Spectral theory | State why the inductive proof gets its first eigenvector / وجود نخستین بردار ویژه در اثبات طیفی. |
| 10. Factorizations and fitting | Complete the full SVD construction; specify nonnegative weights and PCA ties at the cutoff / تکمیل ساخت SVD، وزن‌های کمترین مربعات، و برش PCA در طیف تکراری. |
| 11. Signal | State conjugate pairing (including DC and Nyquist) and the inverse DFT / جفت مزدوج و تبدیل فوریهٔ گسستهٔ وارون. |
| 12. Numerics | Make the simplex ratio test and its unbounded edge case explicit / آزمون نسبت و تشخیص بی‌کرانی هدف. |
| 13. AI practice | Polish array semantics and state the differentiability hypotheses for backpropagation / فرق ضرب ماتریسی و درایه‌ای و فرض‌های پس‌انتشار. |

Sources for the curriculum boundary and references: [class packet and Larson edition mapping](LINEAR-ALGEBRA-CLASS-SOURCE-MAP.md), [AI study route](LINEAR-ALGEBRA-FOR-AI.md), [MIT 18.06](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/), [Mathematics for Machine Learning](https://mml-book.github.io/), and [Introduction to Applied Linear Algebra](https://web.stanford.edu/~boyd/vmls/).

**مرز پوشش / Not claimed:** متن فصل‌های ۸ تا ۱۰ لارسن در نسخهٔ ارسالی در دسترس نبود. احتمال پیوسته، استنباط و بهینه‌سازی غیرخطی مسیرهای مکمل‌اند، نه فصل‌های گم‌شده از این دوره. بررسی حاضر بازخورد استاد یا تأیید رسمی برنامهٔ ICSS نیست.

## دور دوم / Second pass

| Evidence / بررسی | Result / نتیجه |
|---|---|
| Full CMS parser, locale merge and teaching lint / اعتبارسنجی و ادغام واقعی نسخه‌های فارسی و انگلیسی | ۱۴ فصل، ۷۳ درس، بدون خطا یا هشدار |
| Production frontend compiler on CMS-merged lesson bodies / کامپایل کل محتوای دوزبانه با موتور سایت | ۱۴۶ نسخهٔ درس؛ بدون خطای کامپایل یا نشانگر خرابی KaTeX؛ ۶۲۴ نوبت نمایش سؤال (۳۱۲ شناسه × دو زبان). |
| Second-pass coverage repairs / تکمیل شکاف‌های پوشش | یک‌به‌یک و پوشا برای ابعاد متفاوت؛ نرم‌های برداری و تمایز نرم القایی از فروبنیوس؛ ارتباط نرم القایی با بزرگ‌ترین مقدار تکین؛ کران باقیماندهٔ نسبی در برابر خطای نسبی. / Injectivity versus surjectivity, vector and matrix norms, the SVD connection, and the relative residual–error bound. |

The render check is a build-time test, not a usability review of every widget or evidence that updated pages have been deployed. / بررسی رندر در مرحلهٔ ساخت انجام شده؛ معادل بازبینی تجربهٔ تک‌تک ویجت‌ها یا تأیید انتشار عمومی نیست.
