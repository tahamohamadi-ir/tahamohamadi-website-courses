# آزمایشگاه مختلط و نمادگذاری / Complex numbers and notation lab

Python 3.10+ standard library. Run `python labs/CH05-COMPLEX.py` from the draft course directory. No random data or dependencies. / از پوشه دوره اجرا کن؛ داده‌ها مصنوعی و قطعی هستند.

Before execution / پیش از اجرا: predict the complex product, all cube roots of −27, four recurrence terms and the MSE. / ضرب مختلط، سه ریشه، چهار جمله و خطا را دستی محاسبه کن.

Expected output:
```text
three distinct cube roots verified: 3
sequence: [3, 7, 15, 31]
MSE: 2.0
table total: 15
all assertions passed
```

Discussion / تحلیل: Why compare complex floating-point results with a tolerance? Why enumerate all roots instead of a single principal root? Why is the empty product one? Why does one valid counterexample refute a universal claim?

Extension / تمرین: replace n=3 with n=5 in the roots construction for a nonzero complex target; check every root by raising to power n and verify distinctness. Derive a one-based sequence equivalent to the zero-based recurrence. / برای یک هدف مختلط ناصفر پنج ریشه را بساز و با توان پنجم کنترل کن؛ دنباله را به قرارداد یک‌مبنا تبدیل کن.

Standalone Python lab, not a native CMS widget. Execution evidence recorded separately.
