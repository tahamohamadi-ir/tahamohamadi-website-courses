"""CPU lab: descent, conditioning, Newton and BFGS checks."""
import numpy as np
import scipy
from scipy.optimize import minimize, line_search

Q = np.diag([2., 50.])
f = lambda x: float(x @ Q @ x / 2)
g = lambda x: Q @ x
x0 = np.array([3., 1.])
x = x0.copy()
for k in range(1001):
    if np.linalg.norm(g(x)) <= 1e-8:
        break
    old = f(x)
    x -= g(x)/50
    assert f(x) <= old
else:
    raise AssertionError('GD did not converge within cap')
assert f(x) <= (1-2/50)**k * f(x0) + 1e-15
print('GD steps', k, 'gap', f(x), 'grad norm', np.linalg.norm(g(x)))
newton = x0 - np.linalg.solve(Q,g(x0))
assert np.allclose(newton, 0, atol=1e-14)
print('preconditioned GD / quadratic Newton steps 1, gap',f(newton))


def armijo(fun, x, grad, p, c=1e-4, beta=.5, cap=50):
    slope = float(grad @ p)
    if not np.isfinite(slope) or slope >= 0:
        raise ValueError('not a finite descent direction')
    old = fun(x)
    t = 1.
    for j in range(cap):
        trial = fun(x+t*p)
        if np.isfinite(trial) and trial <= old+c*t*slope:
            return t, j+1
        t *= beta
    raise RuntimeError('line search cap reached')

x = np.array([0.,1.])
t, count = armijo(f,x,g(x),-g(x))
assert t==.03125 and count==6
print('Armijo step',t,'trials',count)
try:
    armijo(f,x,g(x),g(x))
except ValueError:
    pass
else:
    raise AssertionError('ascent direction accepted')
try:
    armijo(f,x,g(x),-g(x),cap=1)
except RuntimeError:
    pass
else:
    raise AssertionError('failed search accepted')

# Smooth strongly convex nonquadratic objective; analytic minimizer (0,1).
F = lambda x: float(.5*x[0]**2+.25*x[0]**4+3*(x[1]-1)**2)
G = lambda x: np.array([x[0]+x[0]**3,6*(x[1]-1)])
H = lambda x: np.diag([1+3*x[0]**2,6.])
x = np.array([2.,-2.]); start=x.copy(); trials=0
for k in range(100):
    if np.linalg.norm(G(x))<=1e-8:
        break
    grad=G(x); p=np.linalg.solve(H(x),-grad)
    t,count=armijo(F,x,grad,p); trials+=count
    x=x+t*p
else:
    raise AssertionError('Newton cap reached')
assert np.linalg.norm(x-[0,1])<1e-8
print('damped Newton steps',k,'trial evaluations',trials,'gap',F(x),'grad norm',np.linalg.norm(G(x)))
r=minimize(F,start,jac=G,method='BFGS',options={'gtol':1e-8,'maxiter':100})
assert r.success and np.linalg.norm(G(r.x))<2e-8 and np.linalg.norm(r.x-[0,1])<2e-8
print('SciPy BFGS steps',r.nit,'nfev',r.nfev,'njev',r.njev,'gap',r.fun,'grad norm',np.linalg.norm(G(r.x)))

# Independent checks of a strong Wolfe step and inverse BFGS secant update.
p=-G(start); c1,c2=1e-4,.9
step=line_search(F,G,start,p,c1=c1,c2=c2)[0]
assert step is not None
s=step*p; y=G(start+s)-G(start)
assert F(start+s)<=F(start)+c1*step*(G(start)@p)
assert abs(G(start+s)@p)<=c2*abs(G(start)@p)
assert y@s>0
rho=1/(y@s); V=np.eye(2)-rho*np.outer(s,y)
C=V@V.T+rho*np.outer(s,s)
assert np.allclose(C@y,s,atol=1e-12,rtol=1e-12)
assert np.linalg.eigvalsh(C).min()>0
print('Wolfe step',step,'curvature',y@s,'secant residual',np.linalg.norm(C@y-s))

# An indefinite scalar Hessian can yield an ascent direction.
u=.25; gu=u**3-u; hu=3*u*u-1
assert gu*(-gu/hu)>0 and gu*(-gu/(hu+1))<0
print('NumPy',np.__version__,'SciPy',scipy.__version__)
print('all assertions passed')
