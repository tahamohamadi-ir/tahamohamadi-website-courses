"""Deterministic CPU numerical stability lab; no GPU or AMP benchmark."""
import math
import numpy as np
import scipy
from scipy.special import softmax, logsumexp


def shifted(z):
    z = np.asarray(z, dtype=np.float64)
    if z.ndim != 1 or z.size == 0 or not np.isfinite(z).all():
        raise ValueError('finite nonempty vector required')
    d = z-z.max()
    e = np.exp(d)
    return e/e.sum(), d-math.log(e.sum())

z = np.array([1002., 1000., 998.])
with np.errstate(over='ignore', invalid='ignore'):
    naive = np.exp(z)/np.exp(z).sum()
p, lp = shifted(z)
assert not np.isfinite(naive).all()
assert np.allclose(p, softmax(z), rtol=1e-14, atol=0)
assert np.allclose(p, shifted(z-1000)[0], rtol=1e-14, atol=0)
assert abs(p.sum()-1)<1e-14
print('softmax', p, 'loss target 2', -lp[2])
z2 = np.array([1000., -1000.])
p2, lp2 = shifted(z2)
assert p2[1]==0 and -lp2[1]==2000
print('underflowed probability', p2[1], 'finite loss', -lp2[1])
assert abs(logsumexp(z)-(-lp[0]+z[0]))<1e-12

# Check an analytic gradient by a central directional difference.
v=np.array([.3,-.4,.5]); v/=np.linalg.norm(v)
loss=lambda a: -shifted(a)[1][2]
g=p.copy(); g[2]-=1
fd=(loss(z+1e-4*v)-loss(z-1e-4*v))/(2e-4)
assert abs(fd-g@v)<1e-8
print('directional gradient error', abs(fd-g@v))

# Step sweep on a smooth nonlinear function with known derivative.
f=lambda x: math.sin(x)+x*x
x=.7; exact=math.cos(x)+2*x
hs=[10.**(-k) for k in range(1,18)]
errors=[abs((f(x+h)-f(x-h))/(2*h)-exact) for h in hs]
assert min(errors)<1e-8 and errors[-1]>.1
best=int(np.argmin(errors))
print('central FD best sampled h', hs[best], 'error', errors[best], 'smallest h error',errors[-1])

# Forward tangent and reverse adjoint on q=(xy+sin x)^2.
x,y=0.4,1.3
w=x*y; s=math.sin(x); a=w+s; q=a*a
forward_x=2*a*(y+math.cos(x)); forward_y=2*a*x
adj_a=2*a; adj_w=adj_a; adj_s=adj_a
reverse_x=adj_w*y+adj_s*math.cos(x); reverse_y=adj_w*x
assert np.allclose([forward_x,forward_y],[reverse_x,reverse_y],rtol=1e-15,atol=0)
print('graph gradient',reverse_x,reverse_y)

# CPU FP16 illustration, not hardware mixed-precision training.
small=2.**-30; scale=2.**16
assert np.float16(small)==0
restored=float(np.float16(small*scale))/scale
assert restored==small
print('fp16 tiny',np.float16(small),'scaled/unscaled',restored)
with np.errstate(over='ignore'):
    assert np.isinf(np.float16(1e5))

# Conditioning: independent columns with deliberately different units.
X=np.array([[1.,-1e3], [1.,1e3], [-1.,-1e3], [-1.,1e3]])
b=X@np.array([2.,.003]); scales=np.linalg.norm(X,axis=0)
Xs=X/scales
beta=np.linalg.lstsq(Xs,b,rcond=None)[0]/scales
assert np.allclose(beta,[2.,.003],rtol=1e-12,atol=1e-12)
assert abs(np.linalg.cond(X)-1000)<1e-9
assert abs(np.linalg.cond(Xs)-1)<1e-12
print('condition before/after',np.linalg.cond(X),np.linalg.cond(Xs),'beta',beta)
print('scalar chain 0.8^50, 1.2^50',.8**50,1.2**50)
for bad in ([], [np.inf], [np.nan]):
    try:
        shifted(bad)
    except ValueError:
        pass
    else:
        raise AssertionError('invalid logits accepted')
print('NumPy',np.__version__,'SciPy',scipy.__version__)
print('all assertions passed')
