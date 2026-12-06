# Sensor calibration capstone / پروژه کالیبراسیون حسگر

Synthetic, noiseless data only; no real-world clinical or industrial validity claimed.

## تکلیف / Task
Run `python labs/optimization_lab.py > calibration-results.json` from the draft folder. First solve on paper. Use train = (-1,-1),(0,1),(1,3), test = (2,5),(3,7). The objective is half MSE, with gradient and Hessian specified in lesson 6.7. Start at (0,0), rate .5, 60 steps. Compare analytical (2,1), numerical gradient, first step (2/3,.5), convergence history and held-out MAE/RMSE. Rate 2.2 is a deliberately unstable synthetic comparison, not deployment advice. Include a plot of training loss versus step and explain why test data never enter fitting. Recompute the network example and Jacobian example as separate tasks.

## گزارش / Report
۱. مسئله و منشأ داده مصنوعی / question and synthetic provenance  
۲. مشتق و هسین دستی / manual derivatives and Hessian  
۳. مقایسه گرادیان تحلیلی و عددی / gradient check  
۴. نمودار و تاریخچه همگرایی / convergence history and graph  
۵. MAE و RMSE روی داده آزمون / held-out errors  
۶. محدودیت‌ها و عدم تعمیم به حسگر واقعی / limitations and no real sensor inference

Rubric / بارم: 5 derivation, 5 implementation/gradient check, 4 convergence analysis, 3 held-out evaluation, 3 reproducibility/limitations. Total 20. Submit code, JSON output and report. Use no personal or proprietary data.
