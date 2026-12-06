"""Original deterministic ODE examples. Standard library; not a production solver."""
from math import exp, isfinite
def add(y,k,h):
    if len(y)!=len(k): raise ValueError("Dimension mismatch")
    return tuple(a+h*b for a,b in zip(y,k))
def slope(f,t,y):
    k=tuple(f(t,y))
    if len(k)!=len(y) or not all(map(isfinite,k)): raise ValueError("Invalid derivative")
    return k
def integrate(f,t0,t1,y0,n,method="rk4"):
    if not isinstance(n,int) or isinstance(n,bool) or n<1 or not (isfinite(t0) and isfinite(t1) and t0<t1): raise ValueError("Invalid time grid")
    if method not in ("euler","rk4"): raise ValueError("Unknown method")
    y=tuple(y0)
    if not y or not all(map(isfinite,y)): raise ValueError("Finite nonempty state required")
    h=(t1-t0)/n
    out=[(t0,y)]
    for i in range(n):
        t=t0+i*h
        k1=slope(f,t,y)
        if method=="euler": y=add(y,k1,h)
        else:
            k2=slope(f,t+h/2,add(y,k1,h/2))
            k3=slope(f,t+h/2,add(y,k2,h/2))
            k4=slope(f,t+h,add(y,k3,h))
            y=tuple(a+h*(b+2*c+2*d+e)/6 for a,b,c,d,e in zip(y,k1,k2,k3,k4))
        if not all(map(isfinite,y)): raise ValueError("Nonfinite state")
        out.append((t1 if i+1==n else t0+(i+1)*h,y))
    return out
def stability_factor(z,method):
    if method=="euler": return 1+z
    if method=="rk4": return 1+z+z*z/2+z**3/6+z**4/24
    raise ValueError("Unknown method")
def logistic(t,P0,K,r):
    if not all(map(isfinite,(t,P0,K,r))) or not (0<=P0<=K and K>0 and r>0 and t>=0): raise ValueError("Require forward time and 0<=P0<=K, K,r>0")
    if P0==0: return 0.
    return K*P0/(P0+(K-P0)*exp(-r*t))
def decay_errors(n,method):
    return abs(integrate(lambda t,y:(-y[0],),0,1,(1.,),n,method)[-1][1][0]-exp(-1))
def main():
    for method in ("euler","rk4"):
        for n in (10,20,40,80):
            print(method,n,"endpoint error",decay_errors(n,method))
    for h in (.1,.2,.3):
        data=integrate(lambda t,y:(-10*y[0],),0,10*h,(1.,),10,"euler")
        print("Euler stability",h,stability_factor(-10*h,"euler"),data[-1])
    print("logistic",integrate(lambda t,y:(y[0]*(1-y[0]/10),),0,3,(1.,),300)[-1],logistic(3,1,10,1))
    osc=integrate(lambda t,z:(z[1],-3*z[1]-2*z[0]),0,2,(1.,0.),200)
    print("damped oscillator",osc[-1],"exact displacement",2*exp(-2)-exp(-4))
if __name__=="__main__": main()
