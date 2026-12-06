"""Original deterministic surface/flux examples. Standard library only."""
from math import sin, cos, pi, sqrt, hypot, isfinite, fsum
from pathlib import Path
import runpy
q=runpy.run_path(str(Path(__file__).with_name("integration_lab.py")))["quadrature"]
def cross(u,v):
    if len(u)!=3 or len(v)!=3: raise ValueError("3D vectors required")
    a,b,c=u; x,y,z=v
    return b*z-c*y,c*x-a*z,a*y-b*x
def dot(u,v):
    if len(u)!=len(v): raise ValueError("Dimension mismatch")
    return fsum(a*b for a,b in zip(u,v))
def rect_integral(f,a,b,c,d,n=40):
    if not (a<b and c<d): raise ValueError("Increasing bounds required")
    return q(lambda u:q(lambda v:f(u,v),c,d,n,"simpson"),a,b,n,"simpson")
def scalar_surface(f,r,ru,rv,a,b,c,d,n=40):
    return rect_integral(lambda u,v:f(*r(u,v))*hypot(*cross(ru(u,v),rv(u,v))),a,b,c,d,n)
def flux(F,r,ru,rv,a,b,c,d,n=40,orientation=1):
    if orientation not in (-1,1): raise ValueError("Orientation must be +1 or -1")
    return orientation*rect_integral(lambda u,v:dot(F(*r(u,v)),cross(ru(u,v),rv(u,v))),a,b,c,d,n)
def circle_circulation(F,R=1,n=80):
    if not isfinite(R) or R<=0: raise ValueError("Positive radius required")
    return q(lambda t:dot(F(R*cos(t),R*sin(t),0),(-R*sin(t),R*cos(t),0)),0,2*pi,n,"simpson")
def cube_flux(F,L=1,n=20):
    if not isfinite(L) or L<=0: raise ValueError("Positive side length required")
    total=0.
    # Integrate each pair of opposite faces, with outward signs.
    for axis in range(3):
        others=[i for i in range(3) if i!=axis]
        def component(u,v,z):
            x=[0.,0.,0.]
            x[axis]=z; x[others[0]]=u; x[others[1]]=v
            return F(*x)[axis]
        total+=rect_integral(lambda u,v:component(u,v,L)-component(u,v,0),0,L,0,L,n)
    return total
def main():
    r=lambda u,v:(u,v,2*u)
    ru=lambda u,v:(1,0,2); rv=lambda u,v:(0,1,0)
    print("shell mass",scalar_surface(lambda x,y,z:1+x,r,ru,rv,0,1,0,1),"exact",3*sqrt(5)/2)
    F=lambda x,y,z:(0,0,2)
    print("up/down flux",flux(F,r,ru,rv,0,1,0,1),flux(F,r,ru,rv,0,1,0,1,orientation=-1))
    print("Green circle circulation",circle_circulation(lambda x,y,z:(-y,x,0),2),"exact",8*pi)
    print("Stokes circle",circle_circulation(lambda x,y,z:(-y/2,x/2,0)),"exact",pi)
    print("Gauss cube",cube_flux(lambda x,y,z:(x,y,z),2),"exact",24)
if __name__=="__main__": main()
