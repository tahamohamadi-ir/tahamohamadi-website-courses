# نظریهٔ اطلاعات | Information Theory

شش فصل و بیست درس فارسی و انگلیسی. ابتدا احتمال شرطی، استقلال و امید ریاضی را مرور کن. در فصل‌های ۱ تا ۴ لگاریتم پایهٔ دو و در مثال‌های زیان فصل ۶ لگاریتم طبیعی به کار می‌رود. برای تبدیل نَت به بیت بر لگاریتم طبیعی ۲ تقسیم کن.

Start with conditional probability, independence and expectation. Chapters 1–4 use bits. The classification examples in chapter 6 use natural logarithms and nats.

- [01-discrete-entropy-basics](chapters/01-discrete-entropy-basics.lmd)
- [02-joint-and-conditional-entropy](chapters/02-joint-and-conditional-entropy.lmd)
- [03-cross-entropy-and-kl](chapters/03-cross-entropy-and-kl.lmd)
- [04-mutual-information-and-inequalities](chapters/04-mutual-information-and-inequalities.lmd)
- [05-coding-and-channels](chapters/05-coding-and-channels.lmd)
- [06-machine-learning-applications](chapters/06-machine-learning-applications.lmd)

[آزمون فصل پنجم و پاسخ‌ها](assessments/README.md) · [Python labs](labs/README.md)

## تمرین جمع‌بندی | Final check

در ۸ مشاهده، دو سطر جدول برچسب و ویژگی به ترتیب [۳، ۱] و [۱، ۳] هستند. هزینهٔ پیش‌بینی برچسب با مدل یکنواخت و مدل شرطیِ برازش‌شده روی همین جدول چقدر است؟ اختلاف را به بیت و نَت گزارش کن. اگر ویژگی را کنار بگذاری چه چیزی از دست می‌رود؟

For eight observations the label-by-feature rows are [3, 1] and [1, 3]. Compare a uniform label model with a conditional model fitted to this table. Report the loss difference in bits and nats. What is lost by discarding the feature?

**حل.** مدل یکنواخت یک بیت برای هر برچسب می‌پردازد. در هر ستون نسبت‌ها سه‌چهارم و یک‌چهارم‌اند. شش مشاهده احتمال ۰٫۷۵ و دو مشاهده احتمال ۰٫۲۵ می‌گیرند. میانگین منفی لگاریتم پایهٔ دو برابر ۰٫۸۱۱۳ بیت است. سود ویژگی ۰٫۱۸۸۷ بیت یا ۰٫۱۳۰۸ نَت برای هر مشاهده است. این همان اطلاعات متقابل تجربی است. برای ارزیابی تعمیم باید روی نمونه‌ای مستقل هم زیان را بسنجی.

**Solution.** The uniform model pays one bit per label. Within each column the proportions are 3/4 and 1/4 in either order. Six observations get probability 0.75 and two get 0.25, giving mean loss 0.8113 bits. Dropping the feature costs 0.1887 bits or 0.1308 nats per observation, the empirical mutual information. Evaluate on independent observations to measure generalization.

## Reading

- [Dive into Deep Learning, Information Theory](https://www.d2l.ai/chapter_appendix-mathematics-for-deep-learning/information-theory.html)
- [Softmax Regression](https://www.d2l.ai/chapter_linear-classification/softmax-regression.html)
- [Course plan](../../curriculum/planned-courses/information-theory/course-plan.json)
