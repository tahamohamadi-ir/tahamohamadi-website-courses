"""Synthetic examples from Chapter 9. Python 3.10+ standard library."""
from fractions import Fraction as F
from math import comb, exp, log, factorial
from statistics import mean

def geometric(k,p):
    return (1-p)**(k-1)*p

def hypergeom(N,K,n,k):
    return F(comb(K,k)*comb(N-K,n-k),comb(N,n)) if max(0,n-N+K)<=k<=min(n,K) else F(0)

def beta_update(a,b,n,k):
    a,b=a+k,b+n-k
    return (a,b,F(a,a+b),F(a*b,(a+b)**2*(a+b+1)))

def logistic(eta):
    # Stable on both tails.
    if eta>=0: return 1/(1+exp(-eta))
    v=exp(eta)
    return v/(1+v)

def factorial_example():
    cells=[[[2,4],[4,6]],[[3,5],[9,11]]]
    m=[[F(sum(g),len(g)) for g in row] for row in cells]
    a=[mean(row) for row in m]; b=[mean(col) for col in zip(*m)]
    grand=mean(a); r=2
    ssa=2*r*sum((v-grand)**2 for v in a)
    ssb=2*r*sum((v-grand)**2 for v in b)
    ssab=r*sum((m[i][j]-a[i]-b[j]+grand)**2 for i in range(2) for j in range(2))
    sse=sum((v-m[i][j])**2 for i in range(2) for j in range(2) for v in cells[i][j])
    return ssa,ssb,ssab,sse,tuple(v/(sse/4) for v in (ssa,ssb,ssab))

if __name__=="__main__":
    print("Geometric",geometric(3,F(1,4)))
    print("Hypergeometric",hypergeom(10,4,3,2))
    print("Exponential survival",exp(-1))
    print("Beta posterior",beta_update(2,3,10,7))
    print("Logistic", [logistic((x-1)*log(3)) for x in range(3)])
    print("Factorial ANOVA",factorial_example())
