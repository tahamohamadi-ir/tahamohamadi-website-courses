"""Deterministic convexity diagnostics; sampling is not a proof."""
import numpy as np
import sys

# A chord gap for convex and nonconvex functions (exact examples).
for name, f in [('square', lambda x: x*x), ('negative square', lambda x: -x*x)]:
    a, b, t = -2., 4., .25
    gap = (1-t)*f(a) + t*f(b) - f((1-t)*a+t*b)
    print(name, 'Jensen gap', gap)
    assert gap == (6.75 if name == 'square' else -6.75)

# Finite directional/Hessian tests of quadratic models with known spectra.
models = {'SPD': np.array([[5., 2.], [2., 2.]]),
          'rank deficient': np.array([[1., 1.], [1., 1.]]),
          'indefinite': np.array([[1., 2.], [2., 1.]])}
for name, H in models.items():
    eig = np.linalg.eigvalsh(H)
    x, y = np.array([1., -2.]), np.array([-3., 1.])
    d = y-x
    f = lambda z: .5*z@H@z
    residual = f(y)-f(x)-(H@x)@d
    assert np.isclose(residual, .5*d@H@d)
    print(name, 'eigenvalues', eig, 'tangent gap', residual)
    if name == 'SPD':
        assert np.allclose(eig,[1,6])
        assert .5*eig[0]*(d@d)-1e-12 <= residual <= .5*eig[-1]*(d@d)+1e-12
    elif name == 'rank deficient':
        assert np.allclose(eig,[0,2]) and np.allclose(H@np.array([1.,-1.]),0)
    else:
        v = np.array([1.,-1.])
        assert v@H@v < 0 and np.allclose(eig,[-1,3])

# Ridge makes a rank-deficient least-squares objective strongly convex.
A = np.array([[1., 1.], [2., 2.]])
b = np.array([1., 2.])
lam = .5
H = A.T@A
Hr = H+lam*np.eye(2)
eig = np.linalg.eigvalsh(Hr)
w = np.linalg.solve(Hr,A.T@b)
assert np.allclose(eig,[.5,10.5])
assert np.linalg.norm(Hr@w-A.T@b)<1e-12
assert np.allclose(w,[10/21,10/21])
print('ridge eig',eig,'kappa',eig[-1]/eig[0],'solution',w)

# Constrained first-order certificate for f(x)=(x-4)^2 on [0,2].
xstar=2.
g=2*(xstar-4)
assert min(g*(z-xstar) for z in [0.,2.]) == 0.
assert g != 0
print('boundary gradient',g)
print('Python',sys.version.split()[0],'NumPy',np.__version__)
print('all assertions passed')
