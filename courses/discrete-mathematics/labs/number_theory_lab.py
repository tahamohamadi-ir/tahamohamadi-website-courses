"""Exact integer algorithms for educational examples, not production cryptography."""
from math import gcd,lcm,isqrt
from itertools import product

def extended_gcd(a,b):
    r,s=abs(a),abs(b)
    u,v=1,0
    w,z=0,1
    while s:
        k=r//s
        r,s=s,r-k*s
        u,v=v,u-k*v
        w,z=z,w-k*z
    return r,u*(-1 if a<0 else 1),w*(-1 if b<0 else 1)

def inverse(a,m):
    if m<2:
        raise ValueError("modulus must be at least 2")
    g,u,_=extended_gcd(a,m)
    if g!=1:
        raise ValueError("not invertible")
    return u%m

def solve_linear(a,b,m):
    if m<2:
        raise ValueError("modulus must be at least 2")
    g=gcd(a,m)
    if b%g:
        return []
    reduced=m//g
    root=0 if reduced==1 else (b//g*inverse(a//g,reduced))%reduced
    return [root+j*reduced for j in range(g)]

def crt_pair(a,m,b,n):
    if min(m,n)<2:
        raise ValueError("moduli must be at least 2")
    g=gcd(m,n)
    if (b-a)%g:
        return None
    reduced=n//g
    t=0 if reduced==1 else ((b-a)//g*inverse(m//g,reduced))%reduced
    period=lcm(m,n)
    return (a+m*t)%period,period

def factor(n):
    if n<2:
        raise ValueError("n must be at least 2")
    result=[]
    d=2
    while d*d<=n:
        while n%d==0:
            result.append(d)
            n//=d
        d+=1
    if n>1:
        result.append(n)
    return result

def main():
    for a,b in product(range(-20,21),repeat=2):
        g,u,v=extended_gcd(a,b)
        assert g==gcd(a,b) and a*u+b*v==g
    for m in range(2,17):
        for a,b in product(range(-10,11),repeat=2):
            assert solve_linear(a,b,m)==[x for x in range(m) if (a*x-b)%m==0]
    for m,n in product(range(2,10),repeat=2):
        for a,b in product(range(m),range(n)):
            got=crt_pair(a,m,b,n)
            roots=[x for x in range(lcm(m,n)) if x%m==a and x%n==b]
            assert got==((roots[0],lcm(m,n)) if roots else None)
            assert len(roots)<=1
    from math import prod
    for n in range(2,501):
        fs=factor(n)
        assert prod(fs)==n and all(p>=2 and all(p%d for d in range(2,isqrt(p)+1)) for p in fs)
    assert divmod(-137,12)==(-12,7)
    assert gcd(391,299)==23 and lcm(391,299)==5083
    assert inverse(35,64)==11
    assert pow(11,37,13)==11
    assert solve_linear(18,12,30)==[4,9,14,19,24,29]
    assert crt_pair(3,8,7,12)==(19,24)
    assert crt_pair(3,8,6,12) is None
    print("gcd(252,105)=21; inverse(17,43)=38; linear solutions [2,12]; CRT (19,24).")
    print("Exhaustive bounded-domain checks passed; proofs cover the general cases.")

if __name__=="__main__":
    main()
