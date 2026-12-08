# Conditioning lab / آزمایشگاه شرط‌پذیری

Run `python labs/CH02-CONDITION.py` from the draft root. Python 3.10+ standard library; no random data or packages. The expected floating-point behavior assumes typical binary64 and a conventional libm; platform differences are recorded by the script. Rational diagonal cases are exact.

| k | κ | b-only relative backward error | relative forward error |
|---:|---:|---:|---:|
| 0 | 1 | 1e-8 | 1e-8 |
| 2 | 100 | 1e-8 | 1e-6 |
| 4 | 10000 | 1e-8 | 1e-4 |
| 6 | 1000000 | 1e-8 | 0.01 |
| 8 | 100000000 | 1e-8 | 1 |

First predict why the residual stays fixed while solution error grows. The example constructs an approximate solution rather than running a solver. / قبل از اجرا دلیل ثابت ماندن باقیمانده و رشد خطا را توضیح بده.

For 1−cos(x) at x=1e-9, direct evaluation typically gives zero; the half-angle form has relative error below 1e-14 against the 80-digit Decimal series reference (truncation bound computed separately). The series reference is not exact, and its own arithmetic is finite. A singular s=0 must fail. / مرجع سری تقریبی است و خطای قطع آن جدا محاسبه می‌شود؛ حالت تکین باید رد شود.

Extension: change delta to 1e-10, tabulate exact results and repeat with float. Find when the forward error exceeds 1%. Explain the distinction between ill-conditioned data and algorithm failure. Test x=1e-4 and 1e-8, report both relative errors and the reference truncation bound. / جدول و تحلیل را با ورودی تازه تکرار کن. Standalone lab, not a native PyLab registration.
