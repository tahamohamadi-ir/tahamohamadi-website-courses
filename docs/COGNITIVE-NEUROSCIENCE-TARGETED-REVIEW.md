# Targeted scientific review / بازبینی علمی هدفمند علوم اعصاب شناختی

Baseline: 7910fc8738bad30ace983b0642060c253e3422b5. Targeted review of stimulus-threshold, weber-fechner, cortex-map, recording-history, eeg-bands, fourier-qeeg and relevant glossary entries. This is not a complete review of all 20 lessons or a clinical protocol. The existing lesson slugs, question IDs and canonical answer indices were retained.

| Finding | Repair |
|---|---|
| Detection and JND thresholds treated as universal 50% | Explicit yes/no versus forced-choice criteria, including chance baseline. |
| Classical Broca/Wernicke localization treated as unique and diagnostic | Distributed language networks; classical aphasia patterns are illustrative, not precise lesion diagnoses. |
| Berger recording date conflated with publication; Adrian chronology and fixed EEG attenuation | 1924 recording / 1929 publication / 1934 confirmation; variable amplitude. |
| Fixed alpha attenuation percentage | Remove unsupported universal percentage. |
| Sampling at the exact Nyquist rate presented as sufficient | Strict band-edge condition, theoretical rate distinguished from practical sampling, anti-aliasing and clinical guideline scope. |
| DFT grid spacing conflated with spectral resolving power | Distinguish unpadded bin spacing and actual resolution; qualify zero padding and coherence interpretation. |

## Verified references / منابع بررسی‌شده
- [Early EEG recordings, 1924–1931](https://pubmed.ncbi.nlm.nih.gov/398691/); [Early history of EEG](https://pubmed.ncbi.nlm.nih.gov/23377440/).
- [Making a case for endovascular approaches for neural recording and stimulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC9928900/) — ECoG amplitude.
- [Psychophysics of Vision](https://www.ncbi.nlm.nih.gov/books/NBK11513/) and [Bayesian adaptive methods for sensitivity thresholds](https://pmc.ncbi.nlm.nih.gov/articles/PMC4523789/).
- [Current controversies on Wernicke's area](https://pubmed.ncbi.nlm.nih.gov/28656532/).
- [UC Berkeley Introduction to Bioengineering: Signals and Systems](https://ucb-bioe.github.io/textbook/chapters/01_measuring/11_signals_systems.html) — sampling boundary.
- [IFCN/ILAE routine and sleep EEG minimum recording standards (2023)](https://pubmed.ncbi.nlm.nih.gov/36775678/).
- [Recommendations for neural frequency-domain analyses](https://doi.org/10.1111/psyp.14052) — time window and spectral analysis.

Remaining: full chapter-by-chapter review of neuroimaging, stimulation, sensory pathways, ERP and artifact handling; live rendering and independent subject-matter review. Clinical decisions require qualified assessment. All numerical examples are educational; no diagnosis is implied.

## نقشهٔ توسعه پس از مرور ۲۰ درس اولیه

در چهار فصل اولیه، روش‌های پژوهش، حس، ادراک و تحلیل EEG محور آموزش بودند. در این ارزیابی، داشتن هدف آموزشی، مثال و تمرین مستقل ملاک پوشش یک مبحث است. اشارهٔ گذرا در درس دیگر کافی نیست. این فهرست اولویت توسعه است و جایگزین برنامهٔ رسمی دانشگاه نیست.

| اولویت | وضعیت و دلیل | معیار یادگیری |
|---|---|---|
| پیام عصبی | دو درس تازه در [فصل اول](../courses/cognitive-neuroscience/chapters/01-ch1.lmd) پیش از حواس | مقایسهٔ نرخ شلیک و پیش‌بینی جمع زمانی و مکانی |
| توجه و کنترل اجرایی | دو درس در فصل پنجم و آزمایش مستقل استروپ | تفکیک اثر نشانه از سرعت پاسخ و تحلیل خطاهای تکلیف تداخل |
| حافظه و یادگیری | سه درس فصل ششم و تمرین یادآوری مستقیم و معکوس | تفکیک حافظهٔ کاری، رمزگذاری، تثبیت و بازیابی و ارتباط محتاطانه با انعطاف‌پذیری سیناپسی |
| زبان، حرکت و جهت‌یابی | سه درس و تمرین عددی در فصل هفتم | مقایسهٔ شواهد رفتاری و شبکه‌ای در تولید گفتار، هدایت عمل و مسیریابی |
| ارتباط با هوش مصنوعی | مقایسهٔ نورون و جمع وزن‌دار آغاز شده است | نشان دادن محدودیت مدل بدون حافظه با دو ورودی دارای زمان‌بندی متفاوت |

برای مقایسهٔ دامنه از [برنامهٔ علوم اعصاب شناختی MIT](https://ocw.mit.edu/courses/9-10-cognitive-neuroscience-spring-2006/pages/syllabus/) استفاده شد. منابع دو درس جدید عبارت‌اند از [سلول‌های دستگاه عصبی](https://openstax.org/books/psychology-2e/pages/3-2-cells-of-the-nervous-system)، [انتقال سیناپسی](https://www.ncbi.nlm.nih.gov/books/NBK11089/) و [جمع پتانسیل‌ها](https://www.ncbi.nlm.nih.gov/books/NBK11104/). پارامترهای تمرین‌ها آموزشی‌اند.

## فصل پنجم

[درس‌های توجه و کنترل اجرایی](../courses/cognitive-neuroscience/chapters/05-ch5.lmd) و [آزمایش فارسی استروپ](stroop-fa.html). فایل HTML را ذخیره و در مرورگر باز کن. عوض کردن زبانه هنگام آزمایش دور را از نو شروع می‌کند. زمان‌ها از تغییر نمایش محرک تا پاسخ در مرورگر اندازه‌گیری می‌شوند و با ابزار آزمایشگاهی کالیبره نشده‌اند.

## فصل ششم

[حافظه و یادگیری](../courses/cognitive-neuroscience/chapters/06-ch6.lmd) و [تمرین یادآوری](memory-span-fa.html). برای اجرا، فایل HTML را ذخیره و در مرورگر باز کن. دو تمرین نخست در نمره حساب نمی‌شوند. هر حالت برای هر یک از طول‌های ۳ تا ۶ یک بار اجرا می‌شود. جمع جایگاه‌ها در هر حالت ۱۸ است. این تمرین کوتاه آزمون استاندارد دامنهٔ حافظه نیست.

منابع این فصل شامل [مرور حافظه در OpenStax](https://openstax.org/books/psychology-2e/pages/8-summary)، [سیناپس و ذخیرهٔ حافظه](https://pmc.ncbi.nlm.nih.gov/articles/PMC3367555/) و [تقویت و تضعیف بلندمدت](https://pmc.ncbi.nlm.nih.gov/articles/PMC3118435/) هستند.


## فصل هفتم

[زبان، حرکت و جهت‌یابی](../courses/cognitive-neuroscience/chapters/07-ch7.lmd) شامل سه درس دوزبانه، سه تمرین تعاملی، شش پرسش و سه فلش‌کارت است.
