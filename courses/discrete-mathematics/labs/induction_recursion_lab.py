"""Executable finite checks of chapter 3 examples, not substitutes for proofs."""
from functools import lru_cache

def sum_recursive(n):
    if type(n) is not int or n < 0:
        raise ValueError("nonnegative integer required")
    if n == 0:
        return 0
    return n + sum_recursive(n-1)

def recurrence(n):
    a=2
    for _ in range(n):
        a=3*a+1
    return a

@lru_cache(None)
def represent(n):
    if n==0:
        return ()
    for coin in (3,4):
        if n>=coin:
            rest=represent(n-coin)
            if rest is not None:
                return (coin,)+rest
    return None

def counts(tree):
    if tree is None:  # leaf
        return (1,0)
    left,right=tree
    l1,i1=counts(left)
    l2,i2=counts(right)
    return (l1+l2,1+i1+i2)

def main():
    for n in range(1,51):
        assert sum(4*i-1 for i in range(1,n+1))==n*(2*n+1)
        assert recurrence(n)==(5*3**n-1)//2
        assert sum_recursive(n)==n*(n+1)//2
        odd=n
        while odd%2==0:
            odd//=2
        assert odd%2==1 and n%odd==0
    for n in range(6,51):
        coins=represent(n)
        assert coins is not None and sum(coins)==n and set(coins)<={3,4}
    for t in (None,(None,None),((None,None),None),(None,(None,(None,None)))):
        l,i=counts(t)
        assert l==i+1
    for n in (-1,1.5,True):
        try:
            sum_recursive(n)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid input accepted")
    print("S(5)=15; a_2=22; a_3=67; tree (internal=2) leaves=3.")
    print("Finite checks passed; mathematical proofs cover unbounded domains.")

if __name__=="__main__":
    main()
