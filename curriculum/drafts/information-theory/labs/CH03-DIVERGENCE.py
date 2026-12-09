"""Finite PMFs, log losses and stable logits: independent checks."""
import math

def pmf(p):
    p = tuple(p)
    if not p or any(not math.isfinite(x) or not 0 <= x <= 1 for x in p):
        raise ValueError('invalid mass')
    if not math.isclose(math.fsum(p), 1, rel_tol=0, abs_tol=1e-12):
        raise ValueError('invalid total')
    return p

def pair(p, q):
    p, q = pmf(p), pmf(q)
    if len(p) != len(q):
        raise ValueError('different alphabets')
    return p, q

def ce(p, q):
    p, q = pair(p, q)
    if any(a > 0 and b == 0 for a,b in zip(p,q)):
        return math.inf
    return math.fsum(-a*math.log2(b) for a,b in zip(p,q) if a > 0)

def kl(p, q):
    p, q = pair(p, q)
    if any(a > 0 and b == 0 for a,b in zip(p,q)):
        return math.inf
    return math.fsum(a*(math.log2(a)-math.log2(b)) for a,b in zip(p,q) if a > 0)

def js(p, q):
    p, q = pair(p, q)
    m = [(a+b)/2 for a,b in zip(p,q)]
    return (kl(p,m)+kl(q,m))/2

def bce(z, y):
    return max(z,0)-y*z+math.log1p(math.exp(-abs(z)))

def categorical(z, p):
    p = pmf(p)
    if len(z) != len(p) or any(not math.isfinite(v) for v in z):
        raise ValueError('invalid logits')
    m = max(z)
    d = [v-m for v in z]
    return math.log(math.fsum(math.exp(v) for v in d))-math.fsum(a*v for a,v in zip(p,d) if a > 0)

p, q = [.75,.25], [.5,.5]
assert math.isclose(ce(p,q), ce(p,p)+kl(p,q), abs_tol=1e-12)
assert kl(p,p) == 0
assert kl(p,q) >= 0 and not math.isclose(kl(p,q),kl(q,p))
print('H, CE, forward, reverse',ce(p,p),ce(p,q),kl(p,q),kl(q,p))
assert math.isinf(kl([1,0],[0,1])) and js([1,0],[0,1]) == 1
assert kl([1,0],[.5,.5]) == 1 and math.isinf(kl([.5,.5],[1,0]))
assert math.isclose(js(p,q),js(q,p)) and 0 <= js(p,q) <= 1
assert math.isclose(js(p,q),ce([.625,.375],[.625,.375])-(ce(p,p)+ce(q,q))/2,abs_tol=1e-12)
print('JS',js(p,q))
# Empirical Bernoulli MLE: three ones, one zero.
assert ce(p,p) < ce(p,q)
assert math.isclose(-math.log2(.75**3*.25),4*ce(p,p))
print('NLL bits',4*ce(p,p))
assert bce(1000,0) == 1000 and bce(-1000,1) == 1000
assert bce(1000,1) == 0  # underflows to zero, not exact real value
assert math.isclose(bce(0,.25),math.log(2))
assert categorical([1000,0,-1000],[0,1,0]) == 1000
assert math.isclose(categorical([1,2,3],[.2,.3,.5]),categorical([101,102,103],[.2,.3,.5]))
print('extreme binary/categorical',bce(1000,0),categorical([1000,0,-1000],[0,1,0]))
for a,b in (([.2,.2],[.5,.5]),([1,0],[1]),([math.nan,0],[1,0]),([-1,2],[.5,.5])):
    try:
        kl(a,b)
    except ValueError:
        pass
    else:
        raise AssertionError('invalid PMF accepted')
print('all assertions passed')
