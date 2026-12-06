# Statistics and probability — authoring draft / پیش‌نویس تألیف

Eight bilingual LMD lessons for the first of seven planned chapters, 32 quiz blocks per locale, 24 review cards per locale, eight interactive plots, and 23 glossary terms. Each example and exercise is original. The 20-value lab is explicitly synthetic. This folder is outside courses/ and is NOT synced to the website. Run `python scripts/lmdkit.py check curriculum/drafts/statistics-and-probability`. Full CMS validation, visual widget review, independent scientific review and course registration are required before promotion. The remaining 38 planned lessons are not authored.

## Section-level source map

| Lesson | Reference |
|---|---|
| Statistics, data science and ML | [OpenStax §1.1](https://openstax.org/books/introductory-statistics-2e/pages/1-1-definitions-of-statistics-probability-and-key-terms), [Berkeley Stat 210A](https://www.stat.berkeley.edu/~wfithian/courses/stat210a/introduction.html), [Google ML](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) |
| Population and sample | OpenStax §1.1 |
| Variables | [§1.2](https://openstax.org/books/introductory-statistics-2e/pages/1-2-data-sampling-and-variation-in-data-and-sampling), [§1.3](https://openstax.org/books/introductory-statistics-2e/pages/1-3-frequency-frequency-tables-and-levels-of-measurement) |
| Sampling and bias | §1.2 (unequal inclusion probabilities qualified in original explanation) |
| Tables and graphs | §1.3, [§2.1](https://openstax.org/books/introductory-statistics-2e/pages/2-1-stem-and-leaf-graphs-stemplots-line-graphs-and-bar-graphs), [§2.2](https://openstax.org/books/introductory-statistics-2e/pages/2-2-histograms-frequency-polygons-and-time-series-graphs) |
| Center | [§2.5](https://openstax.org/books/introductory-statistics-2e/pages/2-5-measures-of-the-center-of-the-data) |
| Spread and quartiles | [§2.3](https://openstax.org/books/introductory-statistics-2e/pages/2-3-measures-of-the-location-of-the-data), [§2.7](https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data) |
| 20-observation lab | Original synthetic dataset applying chapters 1–2 |

Quartiles explicitly use the median-of-halves convention; do not assume all software quantile methods agree. This is not an official university syllabus.

## Lab acceptance

Report data provenance and units; counts [2,11,6,1]; mean 13.5; median 13; mode 12; Q1=11, Q3=15.5, IQR=4.5; sample variance 255/19; SD about 3.6635. No population inference from the synthetic records. Use a standard-library verification, and explain an independent exercise without relying on the plot. A live-site check has not yet been performed.
