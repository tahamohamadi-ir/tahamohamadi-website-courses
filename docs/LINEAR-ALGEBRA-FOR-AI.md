# جبر خطی برای هوش مصنوعی / Linear algebra for AI

این مسیر موضوعی از درس‌های خود دوره استفاده می‌کند؛ لازم نیست پیش از اولین مدل همهٔ فصل‌ها را به ترتیب بخوانی. مسیر اصلی را از پیش‌نیازها تا یک مدل خطی طی کن و بعد شاخهٔ مورد نیازت را انتخاب کن. تمرین‌های فصل ۱۳ تألیفی‌اند، نه بازتولید جزوهٔ کلاس. [نقشهٔ منابع کلاس](LINEAR-ALGEBRA-CLASS-SOURCE-MAP.md) دامنهٔ تطبیق با جزوه‌ها را جدا توضیح می‌دهد.

Use this topic-based path rather than reading every chapter before building a first model. Complete the core route through a linear model, then choose a branch. Chapter 13 contains original exercises, not reproductions of class material. The [class source map](LINEAR-ALGEBRA-CLASS-SOURCE-MAP.md) documents that separate correspondence.

| مرحله / Step | درس‌ها / Lessons (relative to the course) | معیار آمادگی / Ready when you can… |
|---|---|---|
| ۱. زبان و شکل داده / Notation and shape | 0: sets, fields and functions; 1–2: systems and matrix operations; 13: array shapes and affine layers | نقش هر محور را بنویسی و شکل خروجی را پیش‌بینی کنی. / Name each axis and predict output shapes. |
| ۲. هندسهٔ برداری / Vector geometry | 3–6: determinants, bases, rank, norms, Gram matrices, projection and QR | رتبه، فضای ستون، اندازهٔ باقیمانده و تعامد آن را توضیح دهی. / Explain rank, column space, residual magnitude and its orthogonality. |
| ۳. حسابان و برازش / Calculus and fitting | 7: differentiation and quadratic minima; 10: QR least squares and ridge; 13: Jacobians and backpropagation | گرادیان یک لایه را با شکل درست به‌دست بیاوری و ریج را با برازش بدون جریمه مقایسه کنی. / Derive a layer's gradient and compare ridge with an unpenalized fit. |
| ۴. احتمال و داده / Probability and data | 13: random vectors and expectation; 7: centering, covariance and whitening; 9: Mahalanobis distance | کوواریانس جامعه را از تخمین نمونه‌ای جدا کنی و جهت واریانس صفر را تشخیص دهی. / Distinguish population from sample covariance and find a zero-variance direction. |
| ۵. تجزیه و محاسبه / Factorizations and computation | 9: spectral theorem and Cholesky; 10: SVD, pseudoinverse and PCA; 12: pivoting and power iteration; 13: truncated-SVD lab | روش حل را انتخاب کنی و خطای بازسازی را جدا از باقیمانده گزارش کنی. / Choose a solve method and distinguish reconstruction error from residual. |
| ۶. شاخهٔ مدل / Choose a branch | 13: scaled dot-product attention; 10: PCA and NMF; 11: Fourier, sampling and EEG | در توجه محور سافت‌مکس را درست تعیین کنی، یا با دادهٔ مصنوعی یک مثال PCA/EEG را از اول بازسازی کنی. / Identify the softmax axis in attention or reproduce a PCA/EEG example with synthetic data. |

## بخش‌های متمایز برای ادامه / Separate follow-on scope

- **پیش‌نیازهای گسترده‌تر AI:** احتمال پیوسته، بیز و درست‌نمایی، استنباط آماری، و بهینه‌سازی غیرخطی باید به‌عنوان درس/مسیر جدا به این دوره متصل شوند. پوشش پیش‌نیازهای برداری و محلی به معنی تکمیل همهٔ ریاضیات ML نیست.
- **کار عملی پیشرفته:** یک پروژهٔ انتهابه‌انتها با دادهٔ مصنوعی، تفکیک آموزش/اعتبارسنجی پیش از مرکزسازی و PCA، خط پایه و تحلیل خطا. پس از آن در شاخهٔ شبکه‌های عصبی، پایدارسازی softmax چندسری و ماسک‌ها؛ در شاخهٔ عددی، SVD روی ماتریس مستطیلی نویزی و مقایسهٔ QR، SVD و ridge.
- **Broader prerequisites:** continuous probability, Bayes and likelihood, statistical inference, and nonlinear optimization belong in linked companion material. Local and vector prerequisites are not the entirety of ML mathematics.
- **Advanced practical work:** an end-to-end synthetic project with a train/validation split before centering or PCA, a baseline and error analysis. Follow it with multi-head masked attention in the neural-network branch or rectangular noisy solves comparing QR, SVD, and ridge in numerical work.

## منابع تکمیلی / Companion references

- [Deisenroth, Faisal & Ong, Mathematics for Machine Learning](https://mml-book.github.io/): linear algebra, matrix decompositions, vector calculus, probability, optimization.
- [Boyd & Vandenberghe, Introduction to Applied Linear Algebra](https://web.stanford.edu/~boyd/vmls/): vectors, matrices and least squares.
- [Vaswani et al., Attention Is All You Need](https://arxiv.org/abs/1706.03762), §3.2.1: scaled dot-product attention.
