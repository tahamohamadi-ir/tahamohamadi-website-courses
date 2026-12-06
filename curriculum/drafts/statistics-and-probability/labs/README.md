# Capstone / پروژه نهایی

The CSV is synthetic, fixed, and contains no personal data. Python 3.10+ standard library only. Run `python labs/regression_capstone.py` from the draft folder. The script embeds the same values as the CSV for copy/paste convenience; regression tests check equality. Do the manual work first. Do not tune on test rows. Part A uses the separate 20-observation dataset in chapter 1.

| Criterion / معیار | Points |
|---|---:|
| Provenance, units, independent unit and fixed split / منشأ و طرح | 15 |
| Descriptive summaries and plots / توصیف و نمودار | 20 |
| Correct fit, residuals, SSE, r, R² / برازش | 20 |
| Conditional inference and assumptions / استنباط و فرض‌ها | 15 |
| Held-out MAE/RMSE vs baseline / ارزیابی آزمون | 15 |
| Reproducible code, report and limitations / بازتولیدپذیری و محدودیت‌ها | 15 |

Total 100. A synthetic experiment is not real evidence. If an empirical extension is attempted, use permission-appropriate data, declare sampling and grouping, and prespecify analysis. Do not claim causality from regression alone.

Acceptance: b0=1, b1=2, training SSE=4, R²=10/11; held-out MAE=RMSE=1, baseline MAE=5/3 and RMSE=sqrt(11/3). Report hypothetical assumptions for slope test. This rubric is a teaching proposal, not an ICSS grading rubric.
