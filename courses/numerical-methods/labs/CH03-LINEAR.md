# Linear solver laboratory / آزمایشگاه حل دستگاه خطی

## Environment / محیط
Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 tested in Linux. Install the pinned packages in an isolated virtual environment: `python -m pip install -r labs/CH03-requirements.txt`; run `python labs/CH03-LINEAR.py` from the draft root. No random data. Results depend on platform/BLAS and rounding; iteration counts are observations, not contractual output. This is standalone and not native PyLab.

## Before execution / پیش از اجرا
Predict the first pivot, the residual versus answer error, and which matrices allow Cholesky or CG. / محور، باقیمانده و خطای جواب و شرایط SPD را پیش‌بینی کن.

## Recorded baseline / خط مبنای ثبت‌شده
Small pivot: unpivoted [0,1], pivoted [1,1].
Main synthetic SPD n=30, x* linearly spaced 1 to 2, b=A x*, residual tolerance 1e-10, cap 10000, zero initial guess.

| Method | Iterations | Relative residual | Relative solution error |
|---|---:|---:|---:|
| LU | — | 1.502e-16 | 9.557e-17 |
| Cholesky | — | 2.031e-16 | 1.215e-16 |
| Jacobi | 33 | 8.565e-11 | 8.891e-11 |
| Gauss–Seidel | 21 | 7.032e-11 | 7.195e-11 |
| CG | 17 | 7.661e-11 | 4.696e-11 |

88 nonzeros vs 900 dense entries. QR regression coefficients [2,2]. Separate diagonal SPD example: plain CG 38 iterations, ideal diagonal PCG 1, residuals 1.185e-12 and 2.432e-16. CG can exceed n iterations in finite precision. These are not timing results. Dense stationary implementation is educational, not optimized. Reference is a constructed float solution with b computed in float; errors are relative to that reference.

## Failure cases / حالت شکست
Indefinite Cholesky and zero-diagonal stationary iteration must raise errors. Nonconverged CG and iteration-cap exhaustion must report failure. The code only supports its nonzero-b, nonzero-reference synthetic cases; do not generalize as a production solver.

## Extension / تمرین مستقل
Change the main diagonal from 4 to 2.1, and then n from 30 to 60; recompute b from a known x*. Verify SPD, report relative residual/error, and compare iteration counts. Separately compare time with repeated runs, same BLAS threads, warmup and median; no time claims until measured. For PCG try a non-diagonal SPD problem with varying diagonal, include setup cost, and report when it does not help. / با داده تازه، اثر ساختار و آستانه را توضیح بده؛ زمان را فقط با اندازه‌گیری گزارش کن.
