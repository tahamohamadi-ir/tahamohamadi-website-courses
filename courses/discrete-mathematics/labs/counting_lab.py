"""Exact finite counting checks. Enumeration is for small instances, not large-scale computation."""
from itertools import product, permutations, combinations, combinations_with_replacement
from math import comb, perm, factorial, prod

def derangements(n):
    return sum((-1)**j * comb(n,j)*factorial(n-j) for j in range(n+1))

def allocations(k,n):
    if n==1:
        yield (k,)
        return
    for a in range(k+1):
        for rest in allocations(k-a,n-1):
            yield (a,)+rest

def main():
    for n in range(1,8):
        for k in range(n+1):
            assert sum(1 for _ in permutations(range(n),k))==perm(n,k)
            assert sum(1 for _ in combinations(range(n),k))==comb(n,k)
            assert comb(n,k)==comb(n,n-k)
            assert sum(comb(n,j) for j in range(n+1))==2**n
        assert derangements(n)==sum(all(i!=a for i,a in enumerate(p)) for p in permutations(range(n)))
    assert derangements(0)==1
    for n in range(1,6):
        for k in range(8):
            assert len(list(allocations(k,n)))==comb(k+n-1,n-1)
            assert len(list(combinations_with_replacement(range(n),k)))==comb(k+n-1,k)
    for n in range(1,8):
        for k in range(n+1):
            assert comb(n,k)*2**(n-k)==sum(2**p.count(0) for p in product((0,1),repeat=n) if p.count(1)==k)
    for boxes in range(1,5):
        for count in range(9):
            assert min(max(v) for v in allocations(count,boxes))==(count+boxes-1)//boxes
    assert len({p for p in permutations("AAABBCD")})==420
    assert sum(1 for p in allocations(5,3) if p[0]<=2)==15
    assert sum(1 for p in allocations(5,4) if p[0]<=2)==46
    assert sum(any(i%d==0 for d in (2,3,5)) for i in range(1,101))==74
    assert sum(1 for p in permutations("ABCDE") if p.index("A")<p.index("B") and abs(p.index("A")-p.index("B"))>1)==36
    print("C(7,3)=35; P(6,3)=120; D(5)=44; constrained allocations=15.")
    print("Bounded exhaustive checks passed. Proofs establish general formulas.")

if __name__=="__main__":
    main()
