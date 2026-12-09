# Rootfinding laboratory / آزمایشگاه ریشه‌یابی

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 tested locally. Use an isolated environment: `python -m pip install -r labs/CH04-requirements.txt`, then `python labs/CH04-ROOTS.py`. No random data. Official SciPy web docs opened are current reference pages (v1.18.0 at retrieval); runtime baseline is specifically 1.17.0. No claim of identical output across versions.

Predict the behavior before running. / قبل از اجرا رفتار روش‌ها را پیش‌بینی کن.

| Method | Iterations | SciPy calls | Absolute residual | Error vs rounded sqrt(7) |
|---|---:|---:|---:|---:|
| Bisection | 40 | 42 | 5.489e-13 | 1.039e-13 |
| Brent | 7 | 8 | 4.441e-15 | 8.882e-16 |
| Newton | 5 | 10 | 8.882e-16 | 0.000e+00 |
| Secant | 6 | 7 | 8.882e-16 | 0.000e+00 |

Fixed point 27 steps, error 1.861e-13. System Newton four steps, residual 5.409e-13; root near (2,1). All assertions passed. Bisection and Brent share a bracket, Newton and secant share initial region but not information requirements. Shared xtol and rtol are not identical stopping rules. Function_calls includes derivative calls in the Newton configuration. No runtime comparison. Rounded-reference zero does not mean exact real equality.

Failure tests: invalid bracket, zero derivative with nonzero residual, singular Jacobian. / حالت شکست: بازه نامعتبر، مشتق صفر و ژاکوبین تکین.

Extension / تمرین مستقل: use f=(x−2)^4 with x0=3. Compare ordinary and multiplicity-corrected Newton against exact root 2. Explain why sign-based bracketing fails on [1,3] even though a root exists. Repeat with f=x³−2x+2 from zero, identify the two-cycle and use an iteration cap. Measure residual and solution error separately; use an independent known or high-precision reference for any new benchmark. Compare timings only with repeated, controlled measurements. / خطای مکان و باقیمانده را جدا بسنج و علت شکست را توضیح بده.

Standalone lab, not a native PyLab registration; no browser execution claim.
