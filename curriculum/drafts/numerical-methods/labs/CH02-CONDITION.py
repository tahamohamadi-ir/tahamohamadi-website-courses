"""Numerical conditioning lab; Python 3.10+ standard library."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
import math
import sys

def diagonal_case(s, delta):
    if not 0 < s <= 1:
        raise ValueError("require 0 < s <= 1")
    return 1/s, abs(delta), abs(delta/s)

delta = F(1, 10**8)
for k in (0, 2, 4, 6, 8):
    s = F(1, 10**k)
    cond, backward, forward = diagonal_case(s, delta)
    assert cond * backward == forward
    cf, bf, ff = diagonal_case(float(s), float(delta))
    assert math.isclose(cf*bf, ff, rel_tol=1e-14)
    print(k, float(cond), float(backward), float(forward))
try:
    diagonal_case(F(0), delta)
except ValueError:
    pass
else:
    raise AssertionError("singular case must be rejected")

x = 1e-9
direct = 1 - math.cos(x)
stable = 2*math.sin(x/2)**2
with localcontext() as ctx:
    ctx.prec = 80
    xd = D.from_float(x)
    reference = xd**2/2 - xd**4/24 + xd**6/720
    trunc_bound = abs(xd)**8/D(40320)
    ed = abs(D.from_float(direct)-reference)/reference
    es = abs(D.from_float(stable)-reference)/reference
    assert trunc_bound/reference < D("1e-50")
    assert es < D("1e-14")
    assert es < ed
    print("relative errors:", float(ed), float(es))
print("Python:", sys.version.split()[0])
print("all assertions passed")
