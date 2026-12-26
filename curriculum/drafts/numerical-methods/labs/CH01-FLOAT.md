# Floating-point laboratory / آزمایشگاه ممیز شناور

Python 3.10+ standard library; binary64-like float, nearest-even default, no packages or random data. Run `python labs/CH01-FLOAT.py` from the draft root. The script checks required float properties, not all platform rounding settings.

قبل از اجرا: پیش‌بینی کن چرا 2^53+1 به 2^53 گرد می‌شود و چرا ۱/۱۰ نمایش دودویی متناهی ندارد. / Before execution predict the rounding at 2^53 and why 1/10 does not terminate in binary.

Expected: gap 2.220446049250313e-16; sequential / reordered / fsum 0.0 / 1.0 / 1.0; direct / rationalized 0.0 / approximately 5e-19; direct relative error 1, rationalized relative error <1e-15. Decimal at 80 digits is a high-precision approximation, not an exact radical reference; it uses the exact stored binary input converted to Decimal. The invalid-domain log1p test must raise ValueError. Report runtime version and platform; do not infer all languages behave like Python.

تمرین مستقل / Extension: vary x among 1e-4, 1e-8, 1e-12, 1e-18 and compare against Decimal with 80 digits. Report absolute and relative errors in a table. Add a zero reference case and explain why relative error is undefined. / مقایسه خطاها را ثبت کن و در مرجع صفر فقط معیار مطلق گزارش بده.

Standalone file, not yet registered in native PyLab. Execution evidence and browser rendering are separate.
