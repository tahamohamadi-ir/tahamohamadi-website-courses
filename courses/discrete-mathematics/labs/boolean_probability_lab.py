"""Exact finite Boolean and probability checks, not empirical detector estimates."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb

def nand(x,y):
    return 1-(x&y)

def xor_nand(x,y):
    t=nand(x,y)
    return nand(nand(x,t),nand(y,t))

def full_adder(x,y,c):
    return x^y^c, (x&y)|(c&(x^y))

def bayes(prior,sensitivity,false_alarm):
    if not all(0<=p<=1 for p in (prior,sensitivity,false_alarm)):
        raise ValueError("probabilities must be in [0,1]")
    hit=prior*sensitivity
    total=hit+(1-prior)*false_alarm
    if not total:
        raise ValueError("conditioning event has zero probability")
    return hit/total

def binomial(n,k,p):
    return comb(n,k)*p**k*(1-p)**(n-k) if 0<=k<=n else Q(0)

def hypergeom(N,K,n,k):
    if not (0<=K<=N and 0<=n<=N):
        raise ValueError("invalid population or sample size")
    return Q(comb(K,k)*comb(N-K,n-k),comb(N,n)) if max(0,n-N+K)<=k<=min(n,K) else Q(0)

def moments(pmf):
    assert all(p>=0 for p in pmf.values()) and sum(pmf.values())==1
    mu=sum(x*p for x,p in pmf.items())
    var=sum((x-mu)**2*p for x,p in pmf.items())
    assert var==sum(x*x*p for x,p in pmf.items())-mu**2
    return mu,var

def main():
    for x,y,z in product((0,1),repeat=3):
        assert ((x&y)|(x&z)|((1-x)&y))==(y|(x&z))
        assert (1-(x&y))==((1-x)|(1-y))
        assert (1-(x|y))==((1-x)&(1-y))
        assert xor_nand(x,y)==(x^y)
        s,c=full_adder(x,y,z)
        assert x+y+z==s+2*c
    # Compare ripple-carry to integer addition, all 8-bit pairs.
    for a,b in product(range(256),repeat=2):
        c=out=0
        for i in range(8):
            s,c=full_adder((a>>i)&1,(b>>i)&1,c)
            out|=s<<i
        assert out|(c<<8)==a+b
    assert bayes(Q(1,10),Q(8,10),Q(1,10))==Q(8,17)
    assert bayes(Q(2,100),Q(9,10),Q(1,10))==Q(9,58)
    try: bayes(Q(0),Q(1),Q(0))
    except ValueError: pass
    else: raise AssertionError("zero-mass condition accepted")
    cases=0
    for n in range(9):
        for j in range(11):
            p=Q(j,10)
            pmf={k:binomial(n,k,p) for k in range(n+1)}
            oracle={k:Q(0) for k in range(n+1)}
            for bits in product((0,1),repeat=n):
                w=Q(1)
                for bit in bits: w*=p if bit else 1-p
                oracle[sum(bits)]+=w
            assert pmf==oracle
            assert moments(pmf)==(n*p,n*p*(1-p))
            cases+=1
    hcases=0
    for N in range(1,9):
        for K in range(N+1):
            for n in range(N+1):
                pmf={k:hypergeom(N,K,n,k) for k in range(n+1)}
                samples=list(combinations(range(N),n))
                oracle={k:Q(sum(sum(v<K for v in sample)==k for sample in samples),len(samples)) for k in range(n+1)}
                assert pmf==oracle
                assert moments(pmf)[0]==Q(n*K,N)
                hcases+=1
    assert moments({0:Q(1,5),1:Q(1,2),3:Q(3,10)})==(Q(7,5),Q(31,25))
    for p in (Q(1,4),Q(1,2),Q(1)):
        for n in range(1,20):
            assert sum(p*(1-p)**(k-1) for k in range(1,n+1))==1-(1-p)**n
    print(f"65536 ripple-carry pairs; {cases} binomial and {hcases} hypergeometric cases matched exact enumeration.")
    print("Bayes, moments and geometric finite partial sums verified exactly.")
if __name__=="__main__":
    main()
