"""Synthetic arithmetic demonstration; no model fitting or actual imputation."""
from fractions import Fraction as F
from statistics import mean, variance
from math import sqrt

def paired_change(before, after):
    if len(before)!=len(after) or len(before)<2:
        raise ValueError("Equal paired samples, at least two units")
    diff=[b-a for a,b in zip(before,after)]
    return mean(diff),sqrt(variance(diff)/len(diff))

def icc(tau2,sigma2):
    if min(tau2,sigma2)<0 or tau2+sigma2==0:
        raise ValueError("Nonnegative variance components and positive total")
    return F(tau2)/F(tau2+sigma2)

def random_intercept_prediction(m,tau2,sigma2,rbar):
    if m<1 or tau2<0 or sigma2<=0: raise ValueError("Invalid components")
    return F(m*tau2)/F(m*tau2+sigma2)*rbar

def bounded_mean(values,lo,hi):
    if not values or lo>hi: raise ValueError("Invalid inputs")
    obs=[v for v in values if v is not None]
    if any(not lo<=v<=hi for v in obs): raise ValueError("Observed value outside bounds")
    n=len(values); m=n-len(obs)
    return F(sum(obs)+m*lo)/n,F(sum(obs)+m*hi)/n

def rubin(q,u):
    if len(q)!=len(u) or len(q)<2 or any(v<0 for v in u): raise ValueError("Invalid estimates")
    m=len(q); q=list(map(F,q)); u=list(map(F,u))
    qb=mean(q); ub=mean(u); b=variance(q)
    return qb,ub,b,ub+(1+F(1,m))*b

if __name__=="__main__":
    print("Paired change",paired_change([10,15,8,12],[13,19,11,16]))
    print("ICC",icc(4,6),"predicted intercept deviation",random_intercept_prediction(2,4,6,3))
    print("Mean bounds",bounded_mean([2,4,None,6,None],0,10))
    print("Rubin pooling",rubin([4,5,6],[F(1,4)]*3))
