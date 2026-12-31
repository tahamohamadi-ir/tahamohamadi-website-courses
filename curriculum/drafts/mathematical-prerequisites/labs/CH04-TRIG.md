# آزمایشگاه مثلثات و هندسه / Trigonometry and geometry lab

Goal / هدف: distinguish units, verify a rotation invariant and periodic samples using Python 3.10+ standard library. داده‌ها مصنوعی‌اند؛ هیچ استنباط بالینی یا اندازه‌گیری EEG نداریم.

```python
from math import pi, radians, sin, cos, hypot, isclose, atan2

theta = radians(225)
assert isclose(theta, 5*pi/4, abs_tol=1e-12)
assert isclose(sin(theta)**2 + cos(theta)**2, 1, abs_tol=1e-12)

def rotate(x, y, theta):
    return x*cos(theta)-y*sin(theta), x*sin(theta)+y*cos(theta)

x, y = rotate(3, 4, pi/2)
assert isclose(x, -4, abs_tol=1e-12)
assert isclose(y, 3, abs_tol=1e-12)
assert isclose(hypot(x, y), 5, abs_tol=1e-12)
print("rotated:", round(x, 6), round(y, 6))

f = 4
T = 1/f
wave = lambda t: 2+3*sin(2*pi*f*t-pi/2)
for t in [0, 0.03125, 0.1, 0.2]:
    assert isclose(wave(t), wave(t+T), abs_tol=1e-12)
print("period:", T)
print("initial:", round(wave(0), 6))
assert isclose(atan2(1, -1), 3*pi/4, abs_tol=1e-12)
print("quadrant II angle:", round(atan2(1, -1), 6))
```

Expected / انتظار:
```text
rotated: -4.0 3.0
period: 0.25
initial: -1.0
quadrant II angle: 2.356194
```

Predict / پیش‌بینی: rotation by −90 degrees, and the period after doubling frequency. Explain why atan2(1,−1) differs from atan(−1), and why isclose is preferable to exact equality for trig outputs. / علت نیاز به تحمل خطای عددی و تشخیص ربع را توضیح بده.

Extension / تمرین: rotate about (2,1) instead of origin by subtracting center before rotation and adding it afterward. Verify distance to center, not origin. Standalone optional lab; execution evidence separate from CI.
