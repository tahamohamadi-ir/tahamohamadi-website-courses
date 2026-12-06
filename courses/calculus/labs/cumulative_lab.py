"""Synthetic cooling and ridge regression; standard library only."""
from math import exp, log, isfinite

def temperature(t,k=.2):
    return 20+60*exp(-k*t)

def heat(t,k=.2):
    return 30000*(1-exp(-k*t))

def cooling_time(target,k=.2):
    if not 20<target<=80 or k<=0: raise ValueError("invalid target or rate")
    return log(60/(target-20))/k

def cooling(n,method="rk4"):
    if not isinstance(n,int) or n<1 or method not in ("euler","rk4"): raise ValueError("invalid settings")
    h=10/n
    z=-.2*h
    R=1+z if method=="euler" else 1+z+z*z/2+z**3/6+z**4/24
    return [(i*h,20+60*R**i) for i in range(n+1)]

def report(n,method):
    rows=cooling(n,method)
    errors=[abs(T-temperature(t)) for t,T in rows]
    E=sum(100*(a[1]+b[1]-40)/2*(b[0]-a[0]) for a,b in zip(rows,rows[1:]))
    return {"terminal_error":errors[-1],"max_grid_error":max(errors),"heat_error":abs(E-heat(10)),"balance_residual":E-500*(80-rows[-1][1])}

TRAIN=((-1.,-1.),(0.,1.),(1.,3.))
VALID=((-2.,-3.),(2.,5.))
TEST=((-3.,-5.),(3.,7.))

def objective(theta,lam):
    if lam<0: raise ValueError("negative regularization")
    w,b=theta
    return sum((w*x+b-y)**2 for x,y in TRAIN)/(2*len(TRAIN))+lam*w*w/2

def gradient(theta,lam):
    if lam<0: raise ValueError("negative regularization")
    w,b=theta
    return 2*(w-2)/3+lam*w,b-1

def central_gradient(theta,lam,eps=1e-5):
    if eps<=0: raise ValueError("positive epsilon required")
    w,b=theta
    return ((objective((w+eps,b),lam)-objective((w-eps,b),lam))/(2*eps),(objective((w,b+eps),lam)-objective((w,b-eps),lam))/(2*eps))

def optimum(lam):
    if lam<0: raise ValueError("negative regularization")
    return 4/(2+3*lam),1.

def fit(lam,eta,steps,initial=(0.,0.)):
    if eta<=0 or steps<0: raise ValueError("invalid settings")
    theta=initial
    history=[(theta,objective(theta,lam))]
    for _ in range(steps):
        theta=tuple(x-eta*d for x,d in zip(theta,gradient(theta,lam)))
        if not all(map(isfinite,theta)): raise ArithmeticError("nonfinite iterate")
        history.append((theta,objective(theta,lam)))
    return history

def mse(theta,rows):
    w,b=theta
    return sum((w*x+b-y)**2 for x,y in rows)/len(rows)

if __name__=="__main__":
    for method in ("euler","rk4"):
        for n in (10,20,40):
            print(method,n,report(n,method))
    print("time to 30",cooling_time(30))
    for eta in (.5,1.5):
        history=fit(1.,eta,20)
        print("eta",eta,"start",history[0],"end",history[-1])
    _,selected=min((mse(optimum(l),VALID),l) for l in (0.,.1,1.,4.))
    print("validation selection",selected,"test MSE",mse(optimum(selected),TEST))
