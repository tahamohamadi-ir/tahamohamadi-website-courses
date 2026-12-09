"""Synthetic linear-solvers lab; NumPy 2.3.5 / SciPy 1.17.0, Python 3.13.5 tested."""
import numpy as np
import scipy
from scipy.linalg import lu_factor, lu_solve, cholesky, solve_triangular
from scipy.sparse import diags
from scipy.sparse.linalg import cg


def errors(A, b, x, exact):
    return (np.linalg.norm(b-A@x)/np.linalg.norm(b),
            np.linalg.norm(x-exact)/np.linalg.norm(exact))


def stationary(A, b, sequential=False, tol=1e-10, limit=10000):
    x = np.zeros_like(b)
    if np.any(np.diag(A) == 0):
        raise ValueError('zero diagonal')
    for k in range(1, limit+1):
        old = x.copy()
        for i in range(len(b)):
            y = x if sequential else old
            x[i] = (b[i]-A[i,:i]@y[:i]-A[i,i+1:]@old[i+1:])/A[i,i]
        if np.linalg.norm(b-A@x) <= tol*np.linalg.norm(b):
            return x, k
    raise RuntimeError('iteration limit reached')


def cg_run(A, b, M=None):
    count = 0
    def callback(_):
        nonlocal count
        count += 1
    x, info = cg(A, b, M=M, rtol=1e-10, atol=0.0,
                 maxiter=10000, callback=callback)
    if info != 0:
        raise RuntimeError(f'CG status {info}')
    return x, count

# Small-pivot example; reference x=(1,1) is exact for rounded b up to eps.
A = np.array([[1e-20, 1.0], [1.0, 1.0]])
b = np.array([1., 2.])
m = A[1,0]/A[0,0]
y = (b[1]-m*b[0])/(A[1,1]-m*A[0,1])
naive = np.array([(b[0]-A[0,1]*y)/A[0,0], y])
pivoted = lu_solve(lu_factor(A), b)
assert np.linalg.norm(A@naive-b) > 0.1
assert np.linalg.norm(A@pivoted-b) < 1e-12
print('unpivoted / pivoted:', naive, pivoted)

# One SPD system and identical residual tolerance for iterative methods.
n = 30
A = diags([-np.ones(n-1), 4*np.ones(n), -np.ones(n-1)], [-1,0,1], format='csr')
exact = np.linspace(1., 2., n)
b = A@exact
dense = A.toarray()
L = cholesky(dense, lower=True)
x_chol = solve_triangular(L.T, solve_triangular(L,b,lower=True), lower=False)
assert np.allclose(L@L.T,dense,rtol=1e-12,atol=1e-12)
for name, x, steps in [('LU',lu_solve(lu_factor(dense),b),None),('Cholesky',x_chol,None),
                       ('Jacobi',*stationary(dense,b)),('Gauss-Seidel',*stationary(dense,b,True)),
                       ('CG',*cg_run(A,b))]:
    res, err = errors(A,b,x,exact)
    assert res <= 1.1e-10 and err < 1e-8
    print(f'{name:12s} steps={str(steps):>4s} residual={res:.3e} error={err:.3e}')
assert A.nnz == 3*n-2
print('nonzeros / dense entries:', A.nnz, n*n)

# Exact-solution regression, full column rank; reduced QR.
X = np.array([[1.,-1.],[1.,0.],[1.,1.]])
y = np.array([0.,2.,4.])
Q,R = np.linalg.qr(X,mode='reduced')
beta = solve_triangular(R,Q.T@y)
assert np.allclose(beta,[2.,2.],atol=1e-12,rtol=0)
print('QR coefficients:', beta)

# Illustrative ideal diagonal preconditioner (not a general performance claim).
d = np.geomspace(1.,1e4,20)
D = diags(d,format='csr')
b = np.ones(20)
exact = b/d
for name,M in [('CG',None),('PCG',diags(1/d,format='csr'))]:
    x,steps = cg_run(D,b,M)
    res,err = errors(D,b,x,exact)
    assert res < 1.1e-10 and err < 1e-8
    if M is not None:
        assert steps == 1
    print(f'{name:12s} steps={steps} residual={res:.3e} error={err:.3e}')
try:
    cholesky(np.array([[1.,2.],[2.,1.]]),lower=True)
except np.linalg.LinAlgError:
    pass
else:
    raise AssertionError('indefinite input must fail')
try:
    stationary(np.array([[0.,1.],[1.,2.]]),np.ones(2))
except ValueError:
    pass
else:
    raise AssertionError('zero diagonal must fail')
print('NumPy',np.__version__,'SciPy',scipy.__version__)
print('all assertions passed')
