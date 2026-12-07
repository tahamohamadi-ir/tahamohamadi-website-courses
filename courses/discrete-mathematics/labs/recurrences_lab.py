"""Exact operation counts and independent reference checks; not timing benchmarks."""
from bisect import bisect_left
from itertools import combinations_with_replacement
from functools import lru_cache

def recurrence(p,q,a0,a1,n):
    if n==0: return a0
    a,b=a0,a1
    for _ in range(2,n+1): a,b=b,p*b+q*a
    return b

def lower_bound(a,x):
    lo,hi=0,len(a); count=0
    while lo<hi:
        # Instrument the proof obligations for this teaching version.
        assert all(v<x for v in a[:lo]) and all(v>=x for v in a[hi:])
        old=hi-lo
        mid=lo+(hi-lo)//2; count+=1
        if a[mid]<x: lo=mid+1
        else: hi=mid
        assert 0<=hi-lo<=old//2
    assert all(v<x for v in a[:lo]) and all(v>=x for v in a[lo:])
    return lo,count

@lru_cache(None)
def cost(n,a,d):
    if n==1: return 1
    assert n>1 and n%2==0
    return a*cost(n//2,a,d)+n**d

def main():
    for n in range(31):
        assert sum(3+4*i for i in range(n))==3*n+2*n*(n-1)
        assert sum(3**i for i in range(n))==(3**n-1)//2
        assert recurrence(5,-6,2,5,n)==2**n+3**n
        assert recurrence(4,-4,1,4,n)==(n+1)*2**n
        assert recurrence(6,-9,1,6,n)==(n+1)*3**n
    for k in range(13):
        n=2**k
        assert cost(n,2,1)==n*(1+k)
        assert cost(n,4,1)==2*n*n-n
        assert cost(n,2,2)==2*n*n-n
    cases=0
    for n in range(9):
        for a in combinations_with_replacement(range(-2,3),n):
            for x in range(-3,4):
                idx,steps=lower_bound(a,x)
                assert idx==bisect_left(a,x)
                assert steps<=n.bit_length()
                cases+=1
    print(f"{cases} sorted-array lower-bound cases matched bisect_left, with invariants and rank checks.")
    print("Exact recurrences and closed forms verified over bounded inputs.")
    print("Instrumentation checks add cost; theoretical binary-search bound excludes assertions.")
if __name__=="__main__":
    main()
