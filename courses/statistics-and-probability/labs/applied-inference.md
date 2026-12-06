# آزمایشگاه استنباط کاربردی / Applied inference lab

تمام داده‌ها مصنوعی‌اند. / All datasets are synthetic.

Run from the draft course directory: `python labs/applied_inference.py` (Python 3.10+, standard library). First reproduce examples by hand; then verify the script. It uses exact rational arithmetic for counts and sums of squares, enumeration of small tie-free rank assignments, and an orthogonal design with known solution. It is not a production statistical package.

| Task / تمرین | Expected / پاسخ مرجع |
|---|---|
| Goodness of fit / برازش | X²=0.4, df=2, p≈0.81873 |
| Independence / استقلال | X²=50/3, df=1, V≈0.408248 |
| ANOVA | SSB=24, SSW=6, F=12, p=0.008, η²=0.8 |
| Rank test / رتبه | Exact symmetric two-sided p=0.1 |
| Multiple regression / رگرسیون | β=[10,2,3], SSE=4 |
| Planning / برنامه‌ریزی | 63 per group; exact normal-model power checked separately |

The closed-form p computations in this script are specific to χ² df=1 or 2 and F df=(2,6); do not apply them to other degrees of freedom. Optional extension: compare to SciPy chisquare, chi2_contingency(correction=False), f_oneway, and mannwhitneyu(method="exact") using an installed SciPy version; record its version. For regression compare to NumPy lstsq or QR, not direct inversion. No external package execution claimed.

## Transfer exercises / تمرین انتقال
1. Replace the first frequency table with [15,25,20]. Compute statistic and df before running. / جدول اول را با [15,25,20] جایگزین کن.
2. Explain why 100 epochs from one participant are not independent experimental replicates. / دلیل عدم استقلال epochها را توضیح بده.
3. Double every value in the ANOVA groups. Predict F and η². / همه مقادیر ANOVA را دو برابر کن و تغییر F و η² را پیش‌بینی کن.
4. Add a predictor equal to x+z to the orthogonal regression. Explain rank deficiency rather than applying the orthogonal solver. / هم‌خطی کامل را توضیح بده.
5. Increase the target effect in the planning example; predict the direction of change in required n. / اثر افزایش اندازه اثر بر n را تحلیل کن.

Answers: (1) 2.5, df=2; (2) shared participant-level variation; (3) both unchanged; (4) columns linearly dependent, coefficients not unique; (5) smaller required n under fixed assumptions.
