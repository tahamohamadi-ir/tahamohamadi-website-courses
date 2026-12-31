"""Deterministic educational synthetic capstone; Python 3.10+ standard library."""
from math import cos, sin, pi, isclose
from cmath import exp

def calibrate(r, scale=3.0, offset=2.0):
    if scale == 0:
        raise ValueError("nonzero scale required")
    return (r-offset)/scale

def relu(x):
    return max(0.0, x)

def mse(pred, target):
    if len(pred) != len(target) or not pred:
        raise ValueError("nonempty arrays of equal length required")
    return sum((p-y)**2 for p,y in zip(pred,target))/len(pred)

readings = [-1, 2, 8]
targets = [0, 1, 1]
pred = [relu(calibrate(r)) for r in readings]
assert pred == [0.0, 0.0, 2.0]
assert isclose(mse(pred, targets), 2/3, rel_tol=0, abs_tol=1e-12)
assert calibrate(2) == 0
assert relu(-3) == relu(0) == 0
f = 2
T = 1/f
assert isclose(cos(2*pi*f*T), 1, abs_tol=1e-12)
assert isclose(cos(2*pi*f*T/4), 0, abs_tol=1e-12)
z = exp(1j*2*pi*f*T/4)
assert isclose(abs(z), 1, abs_tol=1e-12)
assert isclose(z.imag, 1, abs_tol=1e-12)
for action in (lambda: calibrate(1, scale=0), lambda: mse([], []), lambda: mse([1], [1,2])):
    try:
        action()
    except ValueError:
        pass
    else:
        raise AssertionError("invalid input should fail")
print("prediction:", pred)
print("MSE:", round(mse(pred, targets), 6))
print("period (s):", T)
print("all assertions passed")
