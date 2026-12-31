"""Deterministic modeling lab: LP, epigraph, status and penalty."""
import numpy as np
import scipy
from scipy.optimize import linprog

A = np.array([[1., 1.], [2., 1.]])
c = np.array([3., 2.])
for budget, expected in [(8., (2., 4.)), (10., (4., 2.))]:
    b = np.array([6., budget])
    r = linprog(-c, A_ub=A, b_ub=b, bounds=[(0,None)]*2, method='highs')
    assert r.success and r.status == 0
    assert np.all(r.x >= -1e-9) and np.all(A @ r.x <= b + 1e-9)
    assert np.allclose(r.x, expected, atol=1e-9, rtol=0)
    # Independent upper bound: c is the sum of the two constraint rows.
    assert np.allclose(c, A.sum(axis=0))
    assert abs(c @ r.x - b.sum()) < 1e-9
    print('budget', budget, 'x', r.x, 'value', c @ r.x, 'slack', b-A@r.x)

# Minimize max(|x-2|, |x-8|) with free x and nonnegative t.
A_epi = [[1,-1],[-1,-1],[1,-1],[-1,-1]]
b_epi = [2,-2,8,-8]
r = linprog([0,1], A_ub=A_epi, b_ub=b_epi, bounds=[(None,None),(0,None)], method='highs')
assert r.success and np.allclose(r.x,[5,3],atol=1e-9,rtol=0)
assert abs(max(abs(r.x[0]-2),abs(r.x[0]-8))-r.fun)<1e-9
print('minimax',r.x,'value',r.fun)

# Explicitly distinguish infeasible from unbounded.
bad = linprog([0], A_ub=[[1],[-1]], b_ub=[1,-2], bounds=[(None,None)],method='highs')
unbounded = linprog([-1],bounds=[(0,None)],method='highs')
assert not bad.success and bad.status==2
assert not unbounded.success and unbounded.status==3
print('infeasible status',bad.status,'unbounded status',unbounded.status)

# Quadratic penalty is not equivalent to the original hard constraint x<=2.
for rho in (1,9,99):
    x=(4+2*rho)/(1+rho)
    violation=x-2
    assert violation>0 and abs(violation-2/(1+rho))<1e-12
    print('rho',rho,'penalty minimizer',x,'violation',violation)
print('NumPy',np.__version__,'SciPy',scipy.__version__)
print('all assertions passed')
