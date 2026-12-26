"""Deterministic momentum comparison on an SPD quadratic; no timing claims."""
import numpy as np

H = np.diag([1., 25.])
f = lambda x: .5*x@H@x
g = lambda x: H@x
x0 = np.array([2., -1.])
tol = 1e-6
cap = 2000

def first_order(method):
    x = x0.copy()
    prev = x.copy()
    for k in range(cap+1):
        if np.linalg.norm(g(x)) <= tol:
            return k, x
        if method == 'GD':
            new = x-g(x)/25
        elif method == 'Heavy ball':
            new = x-g(x)/9+(4/9)*(x-prev)
        elif method == 'Nesterov':
            y = x+(2/3)*(x-prev)
            new = y-g(y)/25
        else:
            raise ValueError(method)
        prev, x = x, new
    raise RuntimeError('iteration cap')

for method in ('GD', 'Heavy ball', 'Nesterov'):
    k,x = first_order(method)
    assert np.linalg.norm(g(x)) <= tol and f(x)<1e-12
    print(method, 'steps',k,'gap',f(x),'grad norm',np.linalg.norm(g(x)))
x = x0-np.linalg.solve(H,g(x0))
assert np.linalg.norm(g(x))<=tol
print('Newton quadratic steps',1,'gap',f(x))

# The largest-curvature mode at alpha=2/L alternates, not decays.
assert abs(1-(2/25)*25)==1
print('NumPy',np.__version__)
print('all assertions passed')
