"""Deterministic rootfinding lab; Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 tested."""
import math
import numpy as np
import scipy
from scipy.optimize import root_scalar

f = lambda x: x*x-7
reference = math.sqrt(7)
for method, kwargs in [
    ('bisect', {'bracket': (2.,3.)}),
    ('brentq', {'bracket': (2.,3.)}),
    ('newton', {'x0': 3., 'fprime': lambda x: 2*x}),
    ('secant', {'x0': 2., 'x1': 3.})]:
    s = root_scalar(f, method=method, xtol=1e-12, rtol=1e-14,
                    maxiter=100, **kwargs)
    assert s.converged and abs(s.root-reference)<1e-11
    assert abs(f(s.root))<1e-10
    print(method, s.iterations, s.function_calls,
          f'{abs(f(s.root)):.3e}', f'{abs(s.root-reference):.3e}')

# Contractive map on [2,3], q=1/2: g(x)=x-(x*x-7)/8.
g = lambda x: x-(x*x-7)/8
x = 2.0
for k in range(1,101):
    nxt = g(x)
    assert 2 <= nxt <= 3
    if 0.5/(1-0.5)*abs(nxt-x) <= 1e-12:
        x = nxt
        break
    x = nxt
else:
    raise AssertionError('fixed point iteration cap')
assert abs(x-reference)<1e-11
print('fixed point',k, f'{abs(x-reference):.3e}')

# Newton for two nonlinear equations, positive-root basin.
def F(z):
    x,y = z
    return np.array([x*x+y*y-5, x-y-1])
def J(z):
    x,y = z
    return np.array([[2*x,2*y],[1.,-1.]])
z=np.array([2.5,1.5])
for k in range(20):
    if np.linalg.norm(F(z))<1e-12:
        break
    z += np.linalg.solve(J(z),-F(z))
else:
    raise AssertionError('system iteration cap')
assert np.linalg.norm(z-[2,1])<1e-11
print('system Newton',k,z, f'{np.linalg.norm(F(z)):.3e}')

# Reject nonbracketing interval, zero derivative, singular Jacobian.
try:
    root_scalar(f, method='brentq', bracket=(3.,4.))
except ValueError:
    pass
else:
    raise AssertionError('invalid bracket must fail')
with np.errstate(all='ignore'):
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', RuntimeWarning)
        failed = root_scalar(f, method='newton', x0=0., fprime=lambda x:2*x)
assert not failed.converged
try:
    np.linalg.solve(J([1.,-1.]), -F([1.,-1.]))
except np.linalg.LinAlgError:
    pass
else:
    raise AssertionError('singular Jacobian must fail')
print('NumPy',np.__version__,'SciPy',scipy.__version__)
print('all assertions passed')
