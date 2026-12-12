# Modeling lab / آزمایشگاه مدل‌سازی

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 tested in Linux. Install pinned dependencies in an isolated environment: `python -m pip install -r labs/CH01-requirements.txt`, then `python labs/CH01-MODEL.py`. No RNG or time benchmark. Standalone, not native PyLab.

| B | x | y | reward | slacks |
|---:|---:|---:|---:|---|
| 8 | 2 | 4 | 14 | (0,0) |
| 10 | 4 | 2 | 16 | (0,0) |

Both budgets active; sum of inequalities bounds reward by 6+B. Independent certificate holds for B in [6,12]. Minimax targets 2 and 8 give (x,t)=(5,3); triangle inequality gives lower bound 3. Infeasible case status 2, unbounded status 3. Penalty rho=1/9/99 gives x=3/2.2/2.02, violations 1/.2/.02. All assertions passed. Lab tolerance 1e-9 for these synthetic units; not universal. API pages retrieved for SciPy 1.18.0, runtime 1.17.0.

## Independent assignment / تمرین مستقل
Solve B=5 and B=13; predict optimizer and prove new upper bound. Change minimax targets to −7 and −1; explicitly free x and explain what goes wrong with default nonnegative bounds. Add x≥3 to the original resource model and decide whether it remains feasible. Report status, objective, slacks and independent proof. 
معیارها: صورت‌بندی و واحدها، قیود و حدود درست، محاسبه مستقل مانده، گواه یا توضیح محدودیت، نسخه و بازتولیدپذیری. هر معیار صفر تا دو امتیاز؛ پیشنهاد ۸/۱۰ بدون معیار صفر (ارزیابی آموزشی، نه آستانه روان‌سنجی). For each criterion score 0–2; recommended 8/10 with no zero criterion, instructional only.
