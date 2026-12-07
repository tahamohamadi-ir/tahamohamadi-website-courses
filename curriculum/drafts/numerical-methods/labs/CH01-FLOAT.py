"""Deterministic lab for CPython-compatible binary64; Python 3.10+ stdlib."""
import sys
import math
from decimal import Decimal, localcontext
from fractions import Fraction

if (sys.float_info.radix, sys.float_info.mant_dig, sys.float_info.max_exp) != (2, 53, 1024):
    raise RuntimeError("This lab requires binary64-like float")

def sequential(xs):
    s = 0.0
    for x in xs:
        s += x
    return s

n = 2**53
values = [float(n), 1.0, -float(n)]
assert sequential(values) == 0.0
assert sequential([values[0], values[2], values[1]]) == 1.0
assert math.fsum(values) == 1.0
assert sum([n, 1, -n]) == 1
assert Fraction.from_float(0.1) != Fraction(1, 10)
assert math.ulp(1.0) == 2**-52
assert math.nextafter(1.0, math.inf) - 1.0 == sys.float_info.epsilon
assert math.ulp(0.0) == 2**-1074

x = 1e-18
direct = math.sqrt(1+x)-1
stable = x/(math.sqrt(1+x)+1)
with localcontext() as ctx:
    ctx.prec = 80
    xd = Decimal.from_float(x)
    ref = (1+xd).sqrt()-1
    direct_error = abs(Decimal.from_float(direct)-ref)/abs(ref)
    stable_error = abs(Decimal.from_float(stable)-ref)/abs(ref)
assert direct == 0.0 and direct_error == 1
assert stable_error < Decimal("1e-15")
assert math.expm1(x) != 0.0 and math.exp(x)-1 == 0.0
assert math.log1p(x) != 0.0 and math.log(1+x) == 0.0
assert math.isnan(float("nan"))
try:
    math.log1p(-1.0)
except ValueError:
    pass
else:
    raise AssertionError("Expected domain error")

print("gap at one:", sys.float_info.epsilon)
print("sequential / reordered / fsum:", sequential(values), sequential([values[0],values[2],values[1]]), math.fsum(values))
print("direct / rationalized:", direct, stable)
print("relative errors:", float(direct_error), float(stable_error))
print("all assertions passed")
