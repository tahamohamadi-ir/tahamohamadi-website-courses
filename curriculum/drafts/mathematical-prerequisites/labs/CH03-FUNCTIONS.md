# آزمایشگاه توابع / Functions lab

هدف / Goal: check composition order, inverse round trips, ReLU and clipping, and average rate without differentiation. / ترتیب ترکیب، بازیابی ورودی، محدودسازی و نرخ تغییر متوسط را بررسی کن.

Python 3.10+ standard library; deterministic synthetic inputs. Predict results before running. / داده مصنوعی و قطعی؛ قبل از اجرا پیش‌بینی کن.

```python
from math import sqrt, isclose

f = lambda x: x*x
g = lambda x: 2*x+1
print("composition:", f(g(2)), g(f(2)))
assert f(g(2)) == 25 and g(f(2)) == 9

forward = lambda x: (x-1)**2+2
inverse = lambda y: 1+sqrt(y-2)
for x in [1, 1.5, 3, 5]:
    assert isclose(inverse(forward(x)), x, abs_tol=1e-12)
assert isclose(inverse(18), 5, abs_tol=1e-12)

relu = lambda x: max(0, x)
clip = lambda x: min(3, max(-1, x))
xs = [-4, -1, 2, 5]
print("ReLU:", [relu(x) for x in xs])
print("clipping:", [clip(x) for x in xs])
assert [clip(x) for x in xs] == [-1, -1, 2, 3]
assert relu(-4) == relu(-1) == 0

def secant(f, a, b):
    if a == b:
        raise ValueError("distinct endpoints required")
    return (f(b)-f(a))/(b-a)

assert secant(f, -3, 3) == 0
assert secant(f, 1, 4) == 5
print("secants:", secant(f, -3, 3), secant(f, 1, 4))
```

Expected / انتظار:
```text
composition: 25 9
ReLU: [0, 0, 2, 5]
clipping: [-1, -1, 2, 3]
secants: 0.0 5.0
```

Discuss / تحلیل: Why does clipping lose input information? Why does a zero secant not imply a constant function? Why does inverse require x≥1 and y≥2? / چرا محدودسازی اطلاعات ورودی را از دست می‌دهد؟ چرا شیب متوسط صفر ثابت بودن را تضمین نمی‌کند؟ چرا وارون به شرط دامنه نیاز دارد؟

Extension / تمرین: compare g(f(x)) and f(g(x)) at x=0, 1 and 3; use algebra to identify any equal outputs. Test secant with identical endpoints and explain the exception. / ترکیب‌ها را در سه ورودی مقایسه کن؛ علت خطای دو کران برابر را توضیح بده.

Standalone optional lab, not a native CMS widget. Expected output and author-side verification are distinct from CI and browser review.
