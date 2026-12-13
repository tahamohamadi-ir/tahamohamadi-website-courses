"""Deterministic interpolation and quadrature lab; Python 3.10+ with pinned dependencies."""
import math
import numpy as np
import scipy
from scipy.interpolate import BarycentricInterpolator, CubicSpline
from scipy.integrate import quad, simpson, trapezoid
from scipy.special import roots_legendre

f = lambda x: 1/(1+25*x*x)
grid = np.linspace(-1, 1, 2001)
n = 16
uniform = np.linspace(-1, 1, n+1)
cheb = np.sort(np.cos(np.pi*np.arange(n+1)/n))
errors = {}
for name, nodes in [('uniform', uniform), ('Chebyshev-Lobatto', cheb)]:
    p = BarycentricInterpolator(nodes, f(nodes), rng=0)
    assert np.allclose(p(nodes), f(nodes), atol=1e-12, rtol=0)
    errors[name] = np.max(np.abs(p(grid)-f(grid)))
    print(name, f'grid max error={errors[name]:.6e}')
assert errors['Chebyshev-Lobatto'] < errors['uniform']
s = CubicSpline(uniform, f(uniform), bc_type='natural', extrapolate=False)
assert np.allclose(s(uniform), f(uniform), atol=1e-12, rtol=0)
assert np.allclose(s([-1,1],2), 0, atol=1e-10)
assert np.isnan(s(1.1))
print('natural spline', f'grid max error={np.max(np.abs(s(grid)-f(grid))):.6e}')

# Smooth integral with independent analytic reference.
I = math.expm1(1)
prev = None
for n in (8,16,32,64):
    x = np.linspace(0,1,n+1)
    t, u = abs(trapezoid(np.exp(x),x=x)-I), abs(simpson(np.exp(x),x=x)-I)
    print(n, f'trap={t:.6e}', f'Simpson={u:.6e}', '' if prev is None else f'ratios={prev[0]/t:.3f},{prev[1]/u:.3f}')
    if prev is not None:
        assert 3.9 < prev[0]/t < 4.1 and 15.8 < prev[1]/u < 16.2
    prev = t,u
z,w = roots_legendre(3)
for k in range(6):
    assert abs(np.dot(w,z**k)-(0 if k%2 else 2/(k+1))) < 1e-12
print('Gauss 3 nodes', f'error={abs(np.dot(w,np.exp((z+1)/2))/2-I):.6e}')
# Localized smooth peak; analytic arctangent reference.
g = lambda x: 1/(1+10000*(x-.37)**2)
exact = (math.atan(63)+math.atan(37))/100
out = quad(g,0,1,epsabs=1e-10,epsrel=1e-10,points=[.37],full_output=1)
assert len(out)==3
value, estimate, info = out
assert abs(value-exact)<1e-10
print('adaptive peak',f'error={abs(value-exact):.6e}',f'estimate={estimate:.6e}',f'calls={info["neval"]}')
try:
    CubicSpline([0,0,1],[0,1,2])
except ValueError:
    pass
else:
    raise AssertionError('duplicate spline nodes must fail')
print('NumPy',np.__version__,'SciPy',scipy.__version__)
print('all assertions passed')
