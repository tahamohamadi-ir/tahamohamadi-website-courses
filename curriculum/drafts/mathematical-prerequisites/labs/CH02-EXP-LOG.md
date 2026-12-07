# آزمایشگاه توان و لگاریتم / Powers and logarithms laboratory

**Goal / هدف:** compare additive and multiplicative growth, verify a log product identity, and test a strict integer stopping criterion. / رشد جمعی و ضربی را مقایسه کن، قانون ضرب لگاریتم را بررسی کن و اولین دور صحیح مجاز را بیاب.

**Requirements / نیازمندی:** Python 3.10+ standard library, no dependencies, no random data. These are synthetic quantities, not measured training results. / داده‌ها مصنوعی هستند، نه نتایج واقعی آموزش.

Before running / پیش‌بینی: What is the first integer n with 8*(1/2)^n < 1? Does n=3 qualify? چرا؟

```python
from math import log10, isclose, prod

for n in range(4):
    print(n, 10 + 2*n, round(10*1.2**n, 2))

p = [0.1, 0.01, 0.001]
direct = log10(prod(p))
logspace = sum(log10(x) for x in p)
assert isclose(direct, logspace, rel_tol=0, abs_tol=1e-12)
assert isclose(logspace, -6.0, rel_tol=0, abs_tol=1e-12)
n = 0
while 8 * 0.5**n >= 1:
    n += 1
assert n == 4
print("log product:", round(logspace, 8))
print("strict threshold:", n)
```

Expected output / خروجی مورد انتظار:
```text
0 10 10.0
1 12 12.0
2 14 14.4
3 16 17.28
log product: -6.0
strict threshold: 4
```

Interpretation / تحلیل: Linear growth adds 2 each step; exponential growth multiplies by 1.2. A log product converts multiplication into addition for strictly positive values. A strict threshold excludes equality at n=3. / رشد خطی دو واحد اضافه می‌کند و نمایی در ۱٫۲ ضرب می‌شود. لگاریتم حاصل‌ضرب مثبت‌ها را به جمع تبدیل می‌کند و شرط سخت برابری را حذف می‌کند.

Extension / تمرین: change the factor to 0.8 and derive the first integer crossing before running; report assumptions and compare. For very small positive products, direct floating-point multiplication may underflow; do not call log10 on zero. / ضریب ۰٫۸ را امتحان کن و پیش از اجرا مرز را حساب کن. لگاریتم صفر را محاسبه نکن.

Scope: standalone optional lab, not native CMS widget. Source and expected output are authored; execution evidence must be recorded separately.
