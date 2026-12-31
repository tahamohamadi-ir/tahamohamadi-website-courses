"""Deterministic constrained optimization diagnostics, not a timing benchmark."""
import numpy as np
import scipy
from scipy.optimize import minimize, linprog

# Equality-constrained least norm: x+y=6, weighted objective.
H = np.diag([2., 4.])
A = np.array([[1., 1.]])
b = np.array([6.])
K = np.block([[H, A.T], [A, np.zeros((1,1))]])
z = np.linalg.solve(K, np.r_[np.zeros(2), b])
assert np.allclose(z, [4,2,-8])
assert np.linalg.norm(K@z-np.r_[np.zeros(2),b]) < 1e-10
print('equality', z, 'cost', .5*z[:2]@H@z[:2])

# Bound-constrained quadratic, g(x)=x-2<=0, known lambda=4.
f = lambda x: (x[0]-4)**2
jac = lambda x: np.array([2*(x[0]-4)])
r = minimize(f,[0.],jac=jac,method='SLSQP',constraints=[{'type':'ineq','fun':lambda x: 2-x[0],'jac':lambda x: np.array([-1.])}],options={'ftol':1e-12})
assert r.success and abs(r.x[0]-2)<1e-8
x = r.x[0]; lam = 4.
q = 2*lam-lam**2/4
res = [max(0.,x-2), max(0.,-lam), abs(2*(x-4)+lam), abs(lam*(x-2)), abs(f(r.x)-q)]
assert max(res)<1e-7
print('inequality', x, 'lambda',lam,'cost',f(r.x),'dual',q,'residuals',res)

# Resource LP: primal and independent dual (max c*x, Ax<=b, x>=0).
A = np.array([[1.,1.],[2.,1.]])
b = np.array([6.,8.]); c = np.array([3.,2.])
p = linprog(-c,A_ub=A,b_ub=b,bounds=[(0,None)]*2,method='highs')
d = linprog(b,A_ub=-A.T,b_ub=-c,bounds=[(0,None)]*2,method='highs')
assert p.success and d.success
assert np.allclose(p.x,[2,4]) and np.allclose(d.x,[1,1])
assert abs(c@p.x-b@d.x)<1e-9
assert np.max(np.abs(d.x*(b-A@p.x)))<1e-9
assert np.max(np.abs(p.x*(A.T@d.x-c)))<1e-9
print('LP',p.x,d.x,'gap',b@d.x-c@p.x)

# PGD on [0,2], nonzero raw gradient at optimum.
x = 0.; alpha = .25
for k in range(100):
    nxt = np.clip(x-alpha*2*(x-4),0,2)
    G = (x-nxt)/alpha
    if abs(G)<1e-9:
        break
    x = float(nxt)
else:
    raise RuntimeError('PGD cap')
assert x==2 and G==0 and 2*(x-4)==-4
print('PGD updates',k,'x',x,'mapping',G,'raw gradient',2*(x-4))

# Slater failure: min x subject to x*x<=0, no finite KKT multiplier.
for l in (1.,10.,100.):
    assert -1/(4*l)<0
print('unattained dual values',[-1/(4*l) for l in (1.,10.,100.)])
# Nonconvex gap: min 1-x*x on [-1,1] subject to x=0.
for nu in (-2.,0.,2.):
    # concave quadratic: minimum over interval occurs at endpoint
    assert min(-nu,nu)==-abs(nu)
print('nonconvex primal',1,'dual',0,'gap',1)
print('NumPy',np.__version__,'SciPy',scipy.__version__)
print('all assertions passed')
