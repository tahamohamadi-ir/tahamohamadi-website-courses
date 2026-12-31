"""Deterministic ODE lab; fixed steps, stiffness, adaptive solvers and events."""
import math
import numpy as np
import scipy
from scipy.integrate import solve_ivp

def integrate(method, n):
    h = 1/n
    y = 1.0
    for _ in range(n):
        k1 = -2*y
        if method == 'Euler':
            y += h*k1
        elif method == 'Heun':
            y += h*(k1-2*(y+h*k1))/2
        elif method == 'RK4':
            k2 = -2*(y+h*k1/2)
            k3 = -2*(y+h*k2/2)
            k4 = -2*(y+h*k3)
            y += h*(k1+2*k2+2*k3+k4)/6
        else:
            raise ValueError('unknown method')
    return y

for method, p in [('Euler',1),('Heun',2),('RK4',4)]:
    errors = [abs(integrate(method,n)-math.exp(-2)) for n in (20,40,80,160)]
    ratios = [a/b for a,b in zip(errors,errors[1:])]
    assert abs(ratios[-1]/2**p-1)<0.05
    print(method, 'errors', [f'{v:.6e}' for v in errors], 'last ratio', f'{ratios[-1]:.4f}')

# Stiff forced problem: exact solution cos(t), initial value 1.
# Perturbations decay at rate 1000, although the exact path varies slowly.
f = lambda t,y: -1000*(y-np.cos(t))-np.sin(t)
for method in ('RK45','Radau','BDF'):
    kw = {} if method=='RK45' else {'jac': np.array([[-1000.]])}
    s = solve_ivp(f,(0,2),[1.],method=method,rtol=1e-7,atol=1e-9,dense_output=True,**kw)
    assert s.success and s.status==0 and s.t[-1]==2
    grid=np.linspace(0,2,1001)
    err=np.max(np.abs(s.sol(grid)[0]-np.cos(grid)))
    assert err<2e-6
    print(method,'steps',len(s.t)-1,'nfev',s.nfev,'njev',s.njev,'nlu',s.nlu,'grid error',f'{err:.6e}')

# Stable decay can become unstable in explicit Euler at h=0.03.
lam,h=-100.,0.03
assert abs(1+h*lam)>1 and abs(1/(1-h*lam))<1
print('amplification',1+h*lam,1/(1-h*lam))

# Crossing of half amplitude; exact event time log(2)/2.
def event(t,y):
    return y[0]-0.5
event.terminal=True
event.direction=-1
s=solve_ivp(lambda t,y:-2*y,(0,2),[1.],events=event,rtol=1e-9,atol=1e-11,max_step=.1)
assert s.success and s.status==1 and len(s.t_events[0])==1
err=abs(s.t_events[0][0]-math.log(2)/2)
assert err<1e-8
print('event',f'{s.t_events[0][0]:.10f}','error',f'{err:.6e}')
try:
    solve_ivp(lambda t,y:-2*y,(0,1),[1.],max_step=0)
except ValueError:
    pass
else:
    raise AssertionError('zero max_step must fail')
print('NumPy',np.__version__,'SciPy',scipy.__version__)
print('all assertions passed')
