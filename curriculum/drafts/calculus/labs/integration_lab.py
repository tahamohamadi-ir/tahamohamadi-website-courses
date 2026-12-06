"""Composite quadrature on finite intervals; Python standard library."""
from math import fsum, isfinite, exp, erf, sqrt, pi

def quadrature(f,a,b,n,method):
    if not isinstance(n,int) or n<1 or not (isfinite(a) and isfinite(b) and a<b):
        raise ValueError("Positive integer n and finite a<b required")
    if method not in ("left","right","midpoint","trapezoid","simpson"):
        raise ValueError("Unknown method")
    if method=="simpson" and n%2: raise ValueError("Simpson requires even n")
    h=(b-a)/n
    if method in ("left","right","midpoint"):
        offset={"left":0,"right":1,"midpoint":.5}[method]
        result=h*fsum(f(a+(i+offset)*h) for i in range(n))
    elif method=="trapezoid":
        result=h*fsum((.5 if i in (0,n) else 1)*f(a+i*h) for i in range(n+1))
    else:
        result=h/3*fsum((1 if i in (0,n) else 4 if i%2 else 2)*f(a+i*h) for i in range(n+1))
    if not isfinite(result): raise ValueError("Nonfinite result")
    return result

def trapezoid_samples(times,values):
    if len(times)!=len(values) or len(times)<2: raise ValueError("Matched samples required")
    if any(not isfinite(v) for v in [*times,*values]): raise ValueError("Finite samples required")
    if any(b<=a for a,b in zip(times,times[1:])): raise ValueError("Strictly increasing times required")
    return fsum((b-a)*(u+v)/2 for a,b,u,v in zip(times,times[1:],values,values[1:]))

def error_bound(a,b,n,method,K):
    if not isinstance(n,int) or n<1 or b<=a or K<0: raise ValueError("Invalid bound inputs")
    L=b-a
    if method=="midpoint": return K*L**3/(24*n**2)
    if method=="trapezoid": return K*L**3/(12*n**2)
    if method=="simpson" and n%2==0: return K*L**5/(180*n**4)
    raise ValueError("Unsupported method or odd Simpson n")

if __name__=="__main__":
    for n in (2,4,8,16,32):
        for method in ("midpoint","trapezoid","simpson"):
            value=quadrature(lambda x:x*x,0,1,n,method)
            print(n,method,value,"error",abs(value-1/3),"bound",error_bound(0,1,n,method,0 if method=="simpson" else 2))
    exact=sqrt(pi)/2*erf(1)
    print("Gaussian exp(-x^2), [0,1], reference",exact)
    print("Simpson 32",quadrature(lambda x:exp(-x*x),0,1,32,"simpson"))
    print("Irregular samples",trapezoid_samples([0,.5,2],[0,1,4]))
