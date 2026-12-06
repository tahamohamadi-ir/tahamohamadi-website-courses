"""Synthetic applied inference lab, Python 3.10+ standard library only."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, exp, erfc, sqrt, ceil
from statistics import mean, NormalDist

def chi_square(obs, expected):
    if len(obs) != len(expected) or not obs or any(e <= 0 for e in expected):
        raise ValueError("Positive expectations and equal nonempty shapes required")
    if any(o < 0 for o in obs) or sum(obs) != sum(expected):
        raise ValueError("Nonnegative counts and equal totals required")
    return sum((F(o)-F(e))**2/F(e) for o,e in zip(obs,expected))

def independence(table):
    rows=[sum(r) for r in table]
    cols=[sum(c) for c in zip(*table)]
    n=sum(rows)
    expected=[F(r*c,n) for r in rows for c in cols]
    return chi_square([v for row in table for v in row],expected),expected

def anova(groups):
    n=sum(map(len,groups))
    k=len(groups)
    grand=F(sum(map(sum,groups)),n)
    ssb=sum(len(g)*(F(sum(g),len(g))-grand)**2 for g in groups)
    ssw=sum(sum((F(x)-F(sum(g),len(g)))**2 for x in g) for g in groups)
    return ssb,ssw,(ssb/(k-1))/(ssw/(n-k))

def rank_exact_no_ties(n1,n2,u):
    # Enumerate assignments for small samples; symmetric two-sided tail.
    if n1<1 or n2<1: raise ValueError("Positive group sizes required")
    total=comb(n1+n2,n1)
    if total>100000: raise ValueError("Teaching enumeration too large")
    center=F(n1*n2,2)
    all_u=[sum(r)-n1*(n1+1)//2 for r in combinations(range(1,n1+n2+1),n1)]
    return F(sum(abs(v-center)>=abs(u-center) for v in all_u),total)

def orthogonal_regression():
    # Exact orthogonal design only: not a general OLS solver.
    x=[-1,-1,1,1]; z=[-1,1,-1,1]; y=[6,10,8,16]
    columns=[[1]*4,x,z]
    beta=[F(sum(a*b for a,b in zip(col,y)),sum(a*a for a in col)) for col in columns]
    residuals=[v-sum(b*c for b,c in zip(beta,row)) for v,row in zip(y,zip(*columns))]
    return beta,residuals,sum(e*e for e in residuals)

def planning():
    n=ceil(2*((1.96+.842)*4/2)**2)
    z=NormalDist().inv_cdf(.975)
    shift=2/sqrt(2*16/n)
    exact_power=NormalDist().cdf(-z-shift)+1-NormalDist().cdf(z-shift)
    return n,exact_power

if __name__=="__main__":
    g=chi_square([18,22,20],[20,20,20])
    x,e=independence([[30,10],[20,40]])
    b,w,f=anova([[2,3,4],[4,5,6],[6,7,8]])
    print("GOF",float(g),"p",exp(-float(g)/2))
    print("Independence",float(x),"expected",e,"p",erfc(sqrt(float(x)/2)),"V",sqrt(float(x)/100))
    print("ANOVA",b,w,f,"p",(1+float(f)/3)**-3,"eta2",float(b/(b+w)))
    print("Rank exact",rank_exact_no_ties(3,3,0))
    print("Orthogonal regression",orthogonal_regression())
    print("Sample-size planning",planning())
