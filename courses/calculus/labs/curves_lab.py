"""Original curve geometry examples. Standard library only."""
from math import sin, cos, sqrt, hypot, pi, isfinite, atan2, fsum
from pathlib import Path
import runpy
q=runpy.run_path(str(Path(__file__).with_name("integration_lab.py")))["quadrature"]

def polar_to_cartesian(r,theta):
    if not all(map(isfinite,(r,theta))): raise ValueError("Finite polar coordinates required")
    return r*cos(theta),r*sin(theta)
def cartesian_to_polar(x,y):
    if not all(map(isfinite,(x,y))) or (x==0 and y==0): raise ValueError("Finite nonorigin point required")
    return hypot(x,y),atan2(y,x)
def parametric_length(velocity,a,b,n=400):
    return q(lambda t:hypot(*velocity(t)),a,b,n,"simpson")
def polar_area(radius,a,b,n=400):
    # This is the radial area integral; caller must verify unique coverage for geometric area.
    return q(lambda t:.5*radius(t)**2,a,b,n,"simpson")
def polar_length(radius,derivative,a,b,n=400):
    return q(lambda t:hypot(radius(t),derivative(t)),a,b,n,"simpson")
def cross(u,v):
    if len(u)!=3 or len(v)!=3: raise ValueError("3D vectors required")
    a,b,c=u; x,y,z=v
    return b*z-c*y,c*x-a*z,a*y-b*x
def dot(u,v):
    if len(u)!=len(v): raise ValueError("Dimension mismatch")
    return fsum(x*y for x,y in zip(u,v))
def curvature(v,a):
    if len(v)!=3 or len(a)!=3 or not all(map(isfinite,(*v,*a))): raise ValueError("Finite 3D derivatives required")
    speed=hypot(*v)
    if speed==0: raise ValueError("Nonregular point")
    return hypot(*cross(v,a))/speed**3
def torsion(v,a,j):
    if any(len(x)!=3 for x in (v,a,j)) or not all(map(isfinite,(*v,*a,*j))): raise ValueError("Finite 3D derivatives required")
    c=cross(v,a); den=dot(c,c)
    if den==0: raise ValueError("Frenet torsion undefined at this point")
    return dot(c,j)/den
def helix_derivatives(t,R=3,c=4):
    if not all(map(isfinite,(t,R,c))) or R<=0: raise ValueError("Positive radius and finite inputs required")
    return ((-R*sin(t),R*cos(t),c),(-R*cos(t),-R*sin(t),0),(R*sin(t),-R*cos(t),0))
def sample_path(position,a,b,n=100):
    if not isinstance(n,int) or n<1 or not (isfinite(a) and isfinite(b) and a<b): raise ValueError("Invalid sample grid")
    return [tuple(position(a+(b-a)*i/n)) for i in range(n+1)]
if __name__=="__main__":
    r=lambda t:2*cos(t); dr=lambda t:-2*sin(t)
    print("circle polar area",polar_area(r,-pi/2,pi/2),"exact",pi)
    print("two turns radial integral",polar_area(r,0,2*pi),"multiplicity",2*pi)
    print("circle polar length",polar_length(r,dr,-pi/2,pi/2),"exact",2*pi)
    print("one petal",polar_area(lambda t:2*cos(2*t),-pi/4,pi/4),"exact",pi/2)
    print("parabola length",parametric_length(lambda t:(1,2*t),0,1))
    v,a,j=helix_derivatives(.4)
    print("helix curvature",curvature(v,a),"torsion",torsion(v,a,j))
    print("helix length",parametric_length(lambda t:helix_derivatives(t)[0],0,2*pi),"exact",10*pi)
