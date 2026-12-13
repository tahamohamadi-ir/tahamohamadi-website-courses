"""Exact finite-distribution examples; no sampled EEG or estimator claims."""
from collections import defaultdict
from itertools import product
from math import fsum, log2, log, isclose, sqrt


def H(masses):
    return fsum(-p*log2(p) for p in masses if p > 0)


def marginal(law, axes):
    out = defaultdict(float)
    for key, p in law.items():
        out[tuple(key[i] for i in axes)] += p
    return out


def entropy(law, axes):
    return H(marginal(law, axes).values())


def mi(law, a, b, c=()):
    return entropy(law, a+c)+entropy(law, b+c)-entropy(law, a+b+c)-entropy(law,c)


def kl(p,q):
    if any(a>0 and b==0 for a,b in zip(p,q)):
        return float('inf')
    return fsum(a*(log2(a)-log2(b)) for a,b in zip(p,q) if a>0)

# XOR: pairwise independence but conditional dependence.
xor = {(a,b,a^b):.25 for a,b in product((0,1), repeat=2)}
assert mi(xor,(0,),(2,)) == mi(xor,(1,),(2,)) == 0
assert mi(xor,(0,),(2,),(1,)) == mi(xor,(0,1),(2,)) == 1
print('XOR', mi(xor,(0,),(2,)), mi(xor,(0,),(2,),(1,)))

# Nonlinear dependence: X uniform on -1,0,1; Y=X^2.
law = {(x,x*x):1/3 for x in (-1,0,1)}
cov = fsum(x*y*p for (x,y),p in law.items())
assert cov == 0  # E[X]=0, both variances positive
assert isclose(mi(law,(0,),(1,)), H([1/3,2/3]))
print('nonlinear covariance, MI',cov,mi(law,(0,),(1,)))

# Fair binary input, two independent flips .1 and .2.
chain = {(x,y,z):.5*(.1 if y!=x else .9)*(.2 if z!=y else .8)
         for x,y,z in product((0,1),repeat=3)}
xy, xz, yz = mi(chain,(0,),(1,)), mi(chain,(0,),(2,)), mi(chain,(1,),(2,))
assert abs(mi(chain,(0,),(2,),(1,)))<1e-12
assert xz<=min(xy,yz)+1e-12
assert isclose(xz,1-H([.26,.74]))
print('chain XY, YZ, XZ',xy,yz,xz)

# Four-class symmetric confusion model; Fano equality for prediction Y.
e=.3; k=4
law={(x,y):(1-e)/k if x==y else e/(k*(k-1))
     for x,y in product(range(k),repeat=2)}
cond=entropy(law,(0,1))-entropy(law,(1,))
assert isclose(cond,H([e,1-e])+e*log2(k-1))
print('Fano error, conditional entropy',e,cond)

# Pinsker in bits; TV via all event subsets as independent reference.
p=[.75,.15,.1]; q=[.5,.3,.2]
tv=fsum(abs(a-b) for a,b in zip(p,q))/2
maxevent=max(abs(fsum(a-b for a,b,s in zip(p,q,mask) if s))
             for mask in product((0,1),repeat=3))
assert isclose(tv,maxevent)
bound=sqrt(log(2)*kl(p,q)/2)
assert tv<=bound
assert isclose(kl(p,q),kl([.75,.25],[.5,.5]))
print('TV, KL bits, Pinsker bound',tv,kl(p,q),bound)
print('all assertions passed')
