# Momentum supplement / آزمایش تکمیلی تکانه

Python 3.13.5, NumPy 2.3.5 CPU. Use the existing chapter requirements and run `python labs/CH03-MOMENTUM.py`. Independent supplemental quadratic, not the same objective as CH03-DESCENT.py. H=diag(1,25), x0=(2,-1), reference x*=0, initial previous iterate equals x0. GD alpha=1/25; heavy ball alpha=1/9, beta=4/9; Nesterov alpha=1/25, beta=2/3. All use independent gradient 2-norm threshold 1e-6; first-order cap 2000. 
| Method | Updates | Gap | Gradient 2-norm |
|---|---:|---:|---:|
| GD | 356 | 4.765932858896682e-13 | 9.763127428131503e-7 |
| Heavy ball | 54 | 1.0003581379028455e-14 | 7.048780513872405e-7 |
| Nesterov | 78 | 4.2003370631108954e-13 | 9.165519148538063e-7 |
| Newton | 1 | 0 | 0 |
All assertions passed. At alpha=2/L largest mode alternates rather than decays. No timing claims, no global acceleration claim for nonquadratic heavy ball. Exact Newton solve has distinct cost. Additional stopping-test gradient evaluations are not counted as solver calls. 
Independent exercise: replace H by diag(1,100), change start, derive parameters and compare with fixed-step GD using the same threshold. Derive and verify the slow-mode repeated-root solutions; track the objective and explain nonmonotone steps. Record actual objective gaps, caps, norms, versions and limitations. / برای مدل جدید پارامترها را دوباره استخراج و خطا و معیار توقف را ثبت کن.