"""Original engineering integration examples. Standard library only."""
from math import pi,sqrt,fsum,isfinite
from pathlib import Path
import runpy
q=runpy.run_path(str(Path(__file__).with_name("integration_lab.py")))["quadrature"]

def area_between(f,g,a,b,n=200):
    return q(lambda x:abs(f(x)-g(x)),a,b,n,"simpson")
def washer_volume(R,r,a,b,n=200):
    def integrand(x):
        outer,inner=R(x),r(x)
        if not (isfinite(outer) and isfinite(inner) and 0<=inner<=outer): raise ValueError("Invalid radii")
        return pi*(outer**2-inner**2)
    return q(integrand,a,b,n,"simpson")
def shell_volume(radius,height,a,b,n=200):
    # Caller must ensure unique shell radii and no overlapping coverage.
    def integrand(x):
        r,h=radius(x),height(x)
        if not (isfinite(r) and isfinite(h) and r>=0 and h>=0): raise ValueError("Invalid shell")
        return 2*pi*r*h
    return q(integrand,a,b,n,"simpson")
def arc_length(derivative,a,b,n=200):
    return q(lambda x:sqrt(1+derivative(x)**2),a,b,n,"simpson")
def surface_revolution(radius,derivative,a,b,n=200):
    def integrand(x):
        r=radius(x)
        if not isfinite(r) or r<0: raise ValueError("Invalid radius")
        return 2*pi*r*sqrt(1+derivative(x)**2)
    return q(integrand,a,b,n,"simpson")
def rod_center(density,a,b,n=200):
    def checked(x):
        v=density(x)
        if not isfinite(v) or v<0: raise ValueError("Invalid density")
        return v
    m=q(checked,a,b,n,"simpson")
    if m<=0: raise ValueError("Positive mass required")
    return m,q(lambda x:x*checked(x),a,b,n,"simpson")/m
def hydro_force(width,a,b,rho=1000,g=9.8,n=200):
    if not (isfinite(rho) and isfinite(g) and rho>0 and g>0 and 0<=a<b): raise ValueError("Invalid depth or constants")
    def integrand(depth):
        w=width(depth)
        if not isfinite(w) or w<0: raise ValueError("Invalid width")
        return rho*g*depth*w
    return q(integrand,a,b,n,"simpson")
if __name__=="__main__":
    print("area",area_between(lambda x:x,lambda x:x*x,-1,1),"exact 1 (split at crossing for general accuracy)")
    print("washer",washer_volume(lambda x:2,lambda x:x,0,2),"shell",shell_volume(lambda x:x,lambda x:x,0,2),"exact",16*pi/3)
    print("arc",arc_length(sqrt,0,3),"exact",14/3)
    print("cone lateral",surface_revolution(lambda x:x,lambda x:1,0,2),"exact",4*pi*sqrt(2))
    print("hydrostatic",hydro_force(lambda d:2,1,3),"exact 78400 N")
    print("rod mass, center",rod_center(lambda x:1+x,0,2),"exact (4,7/6)")
