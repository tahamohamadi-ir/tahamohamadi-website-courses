"""Original deterministic examples, standard library. Synthetic data only."""
from math import exp, fsum, hypot, sqrt, isfinite
import json
TRAIN=((-1.,-1.),(0.,1.),(1.,3.))
TEST=((2.,5.),(3.,7.))
def sigmoid(z):
    if z>=0: return 1/(1+exp(-z))
    e=exp(z)
    return e/(1+e)
def network_loss_grad(params,x,y):
    w,b,v=params
    a=sigmoid(w*x+b); error=v*a-y
    dz=error*v*a*(1-a)
    return .5*error**2,(dz*x,dz,error*a)
def central_gradient(f,params,h=1e-5):
    if not isfinite(h) or h<=0: raise ValueError("Positive finite h required")
    out=[]
    for i in range(len(params)):
        plus=list(params); minus=list(params)
        plus[i]+=h; minus[i]-=h
        out.append((f(tuple(plus))-f(tuple(minus)))/(2*h))
    return tuple(out)
def calibration_loss_grad(params,data=TRAIN):
    if not data: raise ValueError("Nonempty data required")
    w,b=params; residuals=[(x,w*x+b-y) for x,y in data]
    n=len(residuals)
    return fsum(r*r for x,r in residuals)/(2*n),(fsum(x*r for x,r in residuals)/n,fsum(r for x,r in residuals)/n)
def gradient_descent(loss_grad,start,eta,steps):
    if not isfinite(eta) or eta<=0 or not isinstance(steps,int) or steps<0: raise ValueError("Invalid controls")
    w=tuple(start); history=[]
    for k in range(steps+1):
        loss,g=loss_grad(w)
        if len(g)!=len(w) or not all(map(isfinite,(loss,*g,*w))): raise ValueError("Invalid/nonfinite state")
        history.append(dict(step=k,params=w,loss=loss,gradient_norm=hypot(*g)))
        if k<steps: w=tuple(x-eta*dx for x,dx in zip(w,g))
    return history
def heldout_metrics(params,data=TEST):
    w,b=params; errors=[w*x+b-y for x,y in data]
    if not errors: raise ValueError("Nonempty evaluation data required")
    return dict(mae=fsum(abs(e) for e in errors)/len(errors),rmse=sqrt(fsum(e*e for e in errors)/len(errors)))
def robot_tip(q):
    from math import cos,sin
    a,b=q
    return (cos(a)+cos(a+b),sin(a)+sin(a+b))
def robot_jacobian(q):
    from math import cos,sin
    a,b=q
    return ((-sin(a)-sin(a+b),-sin(a+b)),(cos(a)+cos(a+b),cos(a+b)))
def main():
    network=lambda p:network_loss_grad(p,2,0)
    net=gradient_descent(network,(0.,0.,2.),.1,1)
    fit=gradient_descent(calibration_loss_grad,(0.,0.),.5,60)
    unstable=gradient_descent(calibration_loss_grad,(0.,0.),2.2,12)
    return dict(network_gradient=network((0,0,2))[1],network_gradient_numeric=central_gradient(lambda p:network(p)[0],(0,0,2)),network_after=net[-1],calibration_gradient=calibration_loss_grad((0,0))[1],calibration_gradient_numeric=central_gradient(lambda p:calibration_loss_grad(p)[0],(0,0)),calibration_history=fit,heldout=heldout_metrics(fit[-1]["params"]),unstable_history=unstable,analytical_solution=(2,1),robot_jacobian_at_zero=robot_jacobian((0,0)))
if __name__=="__main__":
    print(json.dumps(main(),indent=2))
