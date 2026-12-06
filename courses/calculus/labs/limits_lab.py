"""Original calculus examples; Python 3.10+ standard library."""
from math import sqrt, sin, pi, isfinite
def bisect(f,a,b,steps):
    if not a<b or steps<0: raise ValueError("Invalid bracket or steps")
    fa,fb=f(a),f(b)
    if not isfinite(fa) or not isfinite(fb): raise ValueError("Nonfinite endpoint")
    if fa==0: return a,a
    if fb==0: return b,b
    if (fa>0)==(fb>0): raise ValueError("Sign change required")
    # Caller must justify continuity on bracket.
    for _ in range(steps):
        m=a+(b-a)/2
        if m==a or m==b: break
        fm=f(m)
        if not isfinite(fm): raise ValueError("Nonfinite midpoint")
        if fm==0: return m,m
        if (fm>0)==(fa>0): a,fa=m,fm
        else: b,fb=m,fm
    return a,b

def quadratic_delta(a,eps):
    if eps<=0: raise ValueError("Positive epsilon required")
    return min(1,eps/(2*abs(a)+1))

if __name__=="__main__":
    for n in (2,5,10,20):
        a,b=bisect(lambda x:x*x-3,1,2,n)
        print(n,a,b,"midpoint",(a+b)/2,"error bound",(b-a)/2)
    for eps in (.1,.01,.001):
        print("epsilon",eps,"delta at x=2",quadratic_delta(2,eps))
