"""Synthetic ML optimization: independent certificates and held-out evaluation."""
import numpy as np
import scipy
from scipy.special import expit
from scipy.optimize import brentq

# Ridge: sum loss (not mean), no intercept, rank-deficient design.
X = np.array([[1., 1.], [2., 2.]])
y = np.array([1., 2.])
lam = .5
H = X.T @ X + lam*np.eye(2)
w = np.linalg.solve(H, X.T@y)
assert np.allclose(w, [10/21, 10/21])
assert np.linalg.norm(H@w-X.T@y) < 1e-12
print('ridge', w, 'condition', np.linalg.cond(H))

# Binary logistic mean loss + .5*lam*w^2; x=(-1,1), y=(0,1).
lam = .5
f = lambda w: np.logaddexp(0., -w) + .5*lam*w*w
g = lambda w: expit(w)-1+lam*w
h = lambda w: expit(w)*expit(-w)+lam
ref = brentq(g, 0., 2.)
for method in ('GD', 'Newton'):
    w = 0.
    for k in range(1000):
        if abs(g(w)) <= 1e-10:
            break
        p = -g(w)/(.75 if method == 'GD' else h(w))
        a = 1.
        for _ in range(60):
            if f(w+a*p) <= f(w)+1e-4*a*g(w)*p+1e-15:
                break
            a *= .5
        else:
            raise RuntimeError('line search cap')
        w += a*p
    else:
        raise RuntimeError('iteration cap')
    assert abs(w-ref)<1e-9 and abs(g(w))<=1e-10
    print('logistic', method, k, 'w', w, 'gap', f(w)-f(ref), 'gradient', g(w))
assert np.isfinite(np.logaddexp(0.,1000.))

# Elastic net with normalized orthogonal columns (X.T@X/n=I).
b = np.array([3., -.5, -2.])
l1, l2 = 1., .5
soft = lambda z,t: np.sign(z)*np.maximum(abs(z)-t,0.)
w = soft(b,l1)/(1+l2)
grad = (1+l2)*w-b
assert np.allclose(w,[4/3,0,-2/3])
assert np.all(abs(grad[w==0])<=l1)
assert np.allclose(grad[w!=0]+l1*np.sign(w[w!=0]),0)
print('elastic net',w)

# Linear soft-margin SVM: x=(-2,2), labels=(-1,1), C=1.
x = np.array([-2.,2.]); labels = np.array([-1.,1.])
a = np.array([.125,.125]); C=1.; b0=0.
w = a@(labels*x)
margin = labels*(w*x+b0)
xi = np.maximum(0.,1-margin)
primal = .5*w*w+C*xi.sum()
dual = a.sum()-.5*w*w
assert abs(a@labels)<1e-12 and np.all((0<=a)&(a<=C))
assert np.all(margin+xi>=1) and abs(primal-dual)<1e-12
print('SVM',w,'margin',margin,'gap',primal-dual)

# Reproducible regression capstone: validation selects lambda, test used once.
rng = np.random.default_rng(42)
X = rng.normal(size=(90,5)); y=X@np.array([2.,-1.,0.,0.,.5])+rng.normal(0,.8,90)
tr, va, te = np.arange(50), np.arange(50,70), np.arange(70,90)
assert len(set(tr)&set(va))==len(set(tr)&set(te))==len(set(va)&set(te))==0
mu, sd = X[tr].mean(0), X[tr].std(0)
assert np.all(sd>0)
Xt=(X[tr]-mu)/sd; Xv=(X[va]-mu)/sd
ym=y[tr].mean(); yt=y[tr]-ym
n=len(tr)
A=Xt.T@Xt/n; c=Xt.T@yt/n
records=[]
for lam in (.01,.1,1.,10.):
    H=A+lam*np.eye(5)
    ref=np.linalg.solve(H,c)
    w=np.zeros(5); L=np.linalg.eigvalsh(H)[-1]
    for k in range(10000):
        grad=H@w-c
        if np.linalg.norm(grad)<=1e-8:
            break
        w-=grad/L
    else:
        raise RuntimeError('ridge GD cap')
    assert np.linalg.norm(w-ref)<=1e-8/lam+1e-10
    val=np.mean((Xv@w+ym-y[va])**2)
    records.append((float(val),lam,w.copy()))
    print('validation lambda',lam,'MSE',val,'GD updates',k)
val,lam,w=min(records,key=lambda item:(item[0],item[1]))
# Freeze model before accessing test targets; no refit for this demonstration.
test=np.mean((((X[te]-mu)/sd)@w+ym-y[te])**2)
print('selected lambda',lam,'validation MSE',val,'test MSE',test)
print('NumPy',np.__version__,'SciPy',scipy.__version__)
print('all assertions passed')
