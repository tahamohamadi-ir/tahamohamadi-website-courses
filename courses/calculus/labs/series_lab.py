"""Finite-series and Taylor examples; no numerical test proves convergence."""
from math import fsum, exp, sin, cos, factorial, isfinite
def geometric(a,r,n):
    if not isinstance(n,int) or n<1 or not all(map(isfinite,(a,r))): raise ValueError("Invalid input")
    return fsum(a*r**k for k in range(n))
def exp_taylor(x,n):
    if not isinstance(n,int) or n<0 or not isfinite(x): raise ValueError("Invalid input")
    terms=[1.0]
    for k in range(1,n+1): terms.append(terms[-1]*x/k)
    return fsum(terms)
def lagrange_bound(h,n,M):
    if not isinstance(n,int) or n<0 or M<0 or not isfinite(h) or not isfinite(M): raise ValueError("Invalid input")
    term=M
    for k in range(1,n+2): term*=abs(h)/k
    return term
def required_exp_degree(x,tol,max_degree=100):
    if not isfinite(x) or not isfinite(tol) or tol<=0: raise ValueError("Invalid input")
    M=exp(max(0,x))
    for n in range(max_degree+1):
        if lagrange_bound(x,n,M)<=tol: return n
    raise ValueError("Tolerance not reached within degree limit")
if __name__=="__main__":
    for n in (4,16,64,256):
        print(n,"harmonic",fsum(1/k for k in range(1,n+1)),"alternating",fsum((-1)**(k-1)/k for k in range(1,n+1)))
    for n in range(1,9):
        val=exp_taylor(.5,n)
        print(n,val,"error",abs(exp(.5)-val),"bound",lagrange_bound(.5,n,exp(.5)))
    print("degree for exp(.5) tolerance 1e-6:",required_exp_degree(.5,1e-6))
