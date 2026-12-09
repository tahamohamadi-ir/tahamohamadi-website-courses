"""Synthetic CPU comparison; matched component-gradient budgets, no speed claims."""
import math
import random
import statistics as st
import sys

# f(x)=mean((x-a)^2/2); exact minimizer 3, excess cost (x-3)^2/2.
a = [0., 2., 4., 6.]
assert st.mean(a) == 3 and st.pvariance(a) == 5
pairs = [(i+j)/2 for i in a for j in a]
assert st.pvariance(pairs) == 2.5
print('variance B=1,2', st.pvariance(a), st.pvariance(pairs))

# Same sample-gradient budget; identical sample stream per seed for all methods.
def run(method, seed, batch=4, budget=4000):
    rng = random.Random(seed)
    x, m, v = 10., 0., 0.
    for t in range(1, budget//batch+1):
        g = x - st.mean(rng.choice(a) for _ in range(batch))
        if method == 'SGD':
            x -= .1*g
        elif method == 'decay':
            x -= (2/(t+10))*g
        elif method == 'AdaGrad':
            v += g*g
            x -= .5*g/(math.sqrt(v)+1e-8)
        elif method == 'RMSProp':
            v = .9*v + .1*g*g
            x -= .05*g/(math.sqrt(v)+1e-8)
        elif method == 'Adam':
            m = .9*m + .1*g
            v = .999*v + .001*g*g
            x -= .05*(m/(1-.9**t))/(math.sqrt(v/(1-.999**t))+1e-8)
        else:
            raise ValueError(method)
        assert math.isfinite(x)
    return .5*(x-3)**2

for method in ('SGD','decay','AdaGrad','RMSProp','Adam'):
    gaps = [run(method,s) for s in range(20)]
    assert gaps == [run(method,s) for s in range(20)]
    print(method, 'mean gap', format(st.mean(gaps), '.8g'), 'median', format(st.median(gaps), '.8g'))

# Independent one-step bias correction and coupled vs decoupled decay.
g = 4.
m, v = .1*g, .001*g*g
assert math.isclose(m/(1-.9),g) and math.isclose(v/(1-.999),g*g)
x, g, eta, lam = 2., 0., .1, .2
coupled = x-eta*(g+lam*x)/(abs(g+lam*x)+1e-8)
decoupled = (1-eta*lam)*x
assert abs(coupled-decoupled)>.05
print('coupled, decoupled first step', coupled, decoupled)

# L1 proximal reference: min .5*(x-b)^2 + lam*abs(x).
def soft(z, t):
    return math.copysign(max(abs(z)-t,0.),z)
for b in (-3., -.5, 0., .5, 3.):
    lam = 1.
    sol = soft(b,lam)
    if sol:
        assert abs(sol-b+lam*math.copysign(1,sol))<1e-12
    else:
        assert abs(b)<=lam
    x = 7.
    for _ in range(100):
        x = soft(x-.5*(x-b),.5*lam)
    assert abs(x-sol)<1e-12
print('prox reference', [soft(b,1.) for b in (-3.,-.5,0.,.5,3.)])
print('Python',sys.version.split()[0])
print('all assertions passed')
