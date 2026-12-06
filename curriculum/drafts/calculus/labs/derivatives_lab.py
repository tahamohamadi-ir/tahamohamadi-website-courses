"""Original numerical illustration, not proof of convergence."""
from math import isfinite

def newton(f,df,x,steps=10,tol=1e-10):
    if steps<0 or tol<=0: raise ValueError("Invalid controls")
    history=[float(x)]
    for _ in range(steps):
        y=f(x)
        if not isfinite(y): raise ValueError("Nonfinite residual")
        if abs(y)<=tol: break
        slope=df(x)
        if not isfinite(slope) or abs(slope)<1e-14: raise ValueError("Unusable derivative")
        x=x-y/slope
        if not isfinite(x): raise ValueError("Nonfinite iterate")
        history.append(x)
    return history

def gradient_quadratic(x,c,eta,steps):
    if eta<=0 or steps<0: raise ValueError("Invalid controls")
    out=[x]
    for _ in range(steps):
        x=x-eta*2*(x-c)
        if not isfinite(x): raise ValueError("Nonfinite iterate")
        out.append(x)
    return out

def difference(f,x,h):
    if h==0: raise ValueError("Nonzero h required")
    return (f(x+h)-f(x-h))/(2*h)

if __name__=="__main__":
    print("Newton sqrt(2)",newton(lambda x:x*x-2,lambda x:2*x,2))
    for eta in (.25,.5,1,1.2):
        print("GD eta",eta,gradient_quadratic(7,3,eta,6))
    for h in (1e-1,1e-3,1e-5,1e-9,1e-16):
        print("central difference",h,difference(lambda x:x*x+2*x,3,h))
