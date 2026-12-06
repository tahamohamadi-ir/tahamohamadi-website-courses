# Software laboratory / آزمایشگاه نرم‌افزاری

Same synthetic datasets, same estimands, same reference answers. Work manually first; do not select tests by the smallest p-value.

## مسیر فارسی
۱. محاسبات دستی را انجام بده. ۲. Python 3.12: در محیط مجازی، `pip install -r requirements.txt` و سپس `python core_lab.py` و `python advanced_lab.py`. ۳. R پایه: `Rscript core_lab.R`. ۴. SPSS: فایل `core_lab.sps` را در یک نشست تازه بدون داده ذخیره‌نشده در Syntax Editor اجرا کن؛ داده فعال جایگزین می‌شود. ۵. نسخه نرم‌افزار، طرح، فرض‌ها، اثر، فاصله اطمینان و محدودیت را گزارش کن. SPSS نیازمند اجرای مستقل در نسخه نصب‌شده است.

## English route
Run from this directory. Use Python 3.12 in a virtual environment and install requirements; run core_lab.py and advanced_lab.py. R uses base stats only. SPSS syntax is self-contained; execute in a fresh session without unsaved datasets. Compare outputs with reference-results.json. SPSS execution is not included in CI.

| Task / تمرین | Expected / پاسخ |
|---|---|
| 20 observations: mean, median, sample variance | 13.5, 13, 255/19 |
| Quartiles (median-of-halves) | 11, 15.5 |
| One-sample t | t=2, df=15, p≈0.06395 |
| Paired t | mean change 3.5, t≈12.1244, df=3 |
| Pearson independence | χ²=50/3, df=1, no continuity correction |
| One-way ANOVA | F(2,6)=12, p=.008 |
| OLS training | intercept 1, slope 2, R²=10/11 |
| Held-out MAE/RMSE | OLS 1/1; baseline 5/3 and sqrt(11/3) |

The one-sample dataset is eight 12−sqrt(15) and eight 12+sqrt(15) values to yield mean 12 and sample SD 4 (an artificial calculation illustration, not normal empirical data). Use Pearson row, not continuity correction; classical ANOVA F rather than Welch in this illustration. Quartiles use median-of-halves, not necessarily software defaults. Regression uses training rows only. SPSS test metrics use fixed training predictions; take square roots of mean squared errors. Display .000 does not mean p=0.

## Advanced Python
Actual random-intercept REML fit on synthetic data and proper Bayesian normal-regression MI for one outcome missing under simulated MAR given fully observed x. Draw posterior variance and coefficients before missing outcomes, then apply OLS and Rubin pooling. Not a generic MICE or missing-predictor engine. Delta shifts are sensitivity analysis, not proof of mechanism. Known synthetic truth is never used for imputation fitting. Report convergence, model assumptions and versions.

## References
- [statsmodels MixedLM example](https://www.statsmodels.org/stable/examples/notebooks/generated/mixed_lm_example.html)
- [R stats reference](https://www.stat.ethz.ch/CRAN/doc/manuals/r-patched/packages/stats/refman/stats.html)
- [R chi-square](https://www.stat.ethz.ch/R-manual/R-devel/library/stats/html/chisq.test.html)
- IBM SPSS [T-TEST](https://www.ibm.com/docs/en/spss-statistics/31.0.0?topic=reference-t-test), [ONEWAY](https://www.ibm.com/docs/en/spss-statistics/31.0.0?topic=reference-oneway), [CROSSTABS](https://www.ibm.com/docs/en/spss-statistics/32.0.0?topic=reference-crosstabs), [REGRESSION](https://www.ibm.com/docs/en/spss-statistics/31.0.0?topic=reference-regression).

These labs supplement the 61 lessons without publication promotion. Python/R execution status must be checked in CI; licensed SPSS execution remains separate.
