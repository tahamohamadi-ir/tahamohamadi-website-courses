"""Finite joint entropy and stationary binary Markov checks."""
from itertools import product
from math import fsum, isfinite, isclose, log2


def H(p):
    p = tuple(p)
    if not p or any(not isfinite(x) or x < 0 for x in p):
        raise ValueError('invalid mass')
    if not isclose(fsum(p), 1., rel_tol=0, abs_tol=1e-12):
        raise ValueError('invalid total')
    return fsum(-x*log2(x) for x in p if x > 0)


def joint(table):
    if not table or not table[0] or any(len(r) != len(table[0]) for r in table):
        raise ValueError('nonrectangular or empty table')
    hj = H(x for r in table for x in r)
    px = [fsum(r) for r in table]
    py = [fsum(c) for c in zip(*table)]
    hx, hy = H(px), H(py)
    hyx = fsum(a*H(v/a for v in r) for a,r in zip(px,table) if a > 0)
    hxy = fsum(a*H(v/a for v in c) for a,c in zip(py,zip(*table)) if a > 0)
    assert isclose(hj,hx+hyx,abs_tol=1e-12)
    assert isclose(hj,hy+hxy,abs_tol=1e-12)
    assert hyx <= hy+1e-12 and hxy <= hx+1e-12
    return hx,hy,hj,hyx,hxy

for name,t in [('independent',[[.25,.25],[.25,.25]]),
               ('copy',[[.5,0],[0,.5]]),
               ('noisy',[[.45,.05],[.05,.45]]),
               ('zero row',[[.75,.25],[0,0]])]:
    print(name, *(round(v,9) for v in joint(t)))
assert joint([[.5,0],[0,.5]])[3] == 0
assert isclose(joint([[.45,.05],[.05,.45]])[3],H([.9,.1]))
for t in ([], [[.5],[.5,0]], [[.2,.2]], [[-1,2]]):
    try:
        joint(t)
    except ValueError:
        pass
    else:
        raise AssertionError('invalid joint table accepted')

# Conditional uncertainty can rise on a particular observation.
t = [[.8,0],[.1,.1]]
hx,hy,hj,hyx,hxy = joint(t)
assert H([.5,.5]) > hy and hyx < hy
print('rare context', 'H(Y)',round(hy,9),'H(Y|X)',round(hyx,9))

# Stationary symmetric Markov source: uniform initial bit, flip chance .1.
r = .1
for n in (1,2,4,8):
    masses = []
    for s in product((0,1), repeat=n):
        p = .5
        for a,b in zip(s,s[1:]):
            p *= r if a != b else 1-r
        masses.append(p)
    hn = H(masses)
    assert isclose(hn,1+(n-1)*H([r,1-r]),abs_tol=1e-12)
    print('block',n,round(hn,9),round(hn/n,9))
print('all assertions passed')
