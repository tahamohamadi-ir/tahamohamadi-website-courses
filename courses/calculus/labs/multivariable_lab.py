"""Original multivariable examples; standard library. Numerical checks are not general proofs."""
from math import fsum, hypot, pi, sin, cos, isfinite
def partials(f,x,y,h=1e-5):
    if not isfinite(h) or h<=0: raise ValueError("Positive finite h required")
    return ((f(x+h,y)-f(x-h,y))/(2*h),(f(x,y+h)-f(x,y-h))/(2*h))
def midpoint2(f,a,b,lower,upper,n=100):
    if not isinstance(n,int) or n<1 or not a<b: raise ValueError("Invalid grid")
    dx=(b-a)/n
    vals=[]
    for i in range(n):
        x=a+(i+.5)*dx
        lo,hi=lower(x),upper(x)
        if not (isfinite(lo) and isfinite(hi) and lo<=hi): raise ValueError("Invalid inner bounds")
        dy=(hi-lo)/n
        vals.append(dx*dy*fsum(f(x,lo+(j+.5)*dy) for j in range(n)))
    result=fsum(vals)
    if not isfinite(result): raise ValueError("Nonfinite integral")
    return result
def det2(a,b,c,d):
    return a*d-b*c
def line_work(field,path,velocity,a,b,n=1000):
    if not isinstance(n,int) or n<1 or not a<b: raise ValueError("Invalid grid")
    h=(b-a)/n
    def integrand(t):
        values=field(*path(t)); v=velocity(t)
        if len(values)!=len(v): raise ValueError("Dimension mismatch")
        return fsum(x*y for x,y in zip(values,v))
    val=h*fsum(integrand(a+(i+.5)*h) for i in range(n))
    if not isfinite(val): raise ValueError("Nonfinite work")
    return val
def path_counterexample(x,y):
    if x==0 and y==0: raise ValueError("Origin excluded")
    return x*x*y/(x**4+y*y)
if __name__=="__main__":
    f=lambda x,y:x*x+3*y*y
    print("partials",partials(f,1,2),"exact",(2,12))
    print("triangle integral",midpoint2(lambda x,y:x+y,0,1,lambda x:0,lambda x:1-x),"exact",1/3)
    print("polar disk integral",midpoint2(lambda r,t:r**3,0,1,lambda r:0,lambda r:2*pi),"exact",pi/2)
    F=lambda x,y:(2*x,2*y)
    print("work straight",line_work(F,lambda t:(t,2*t),lambda t:(1,2),0,1))
    print("work curved",line_work(F,lambda t:(t,2*t*t),lambda t:(1,4*t),0,1))
    G=lambda x,y:(-y,x)
    print("circle circulation",line_work(G,lambda t:(cos(t),sin(t)),lambda t:(-sin(t),cos(t)),0,2*pi),"exact",2*pi)
    for x in (.1,.01,.001):
        print("paths",x,path_counterexample(x,x),path_counterexample(x,x*x))
