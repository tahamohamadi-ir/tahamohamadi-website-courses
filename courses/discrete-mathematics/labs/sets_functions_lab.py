"""Finite sets, products, maps and a constructive integer enumeration."""
from itertools import combinations, product

def powerset(A):
    xs=tuple(A)
    return {frozenset(s) for k in range(len(xs)+1) for s in combinations(xs,k)}

def classify(mapping,A,B):
    assert set(mapping)==A and set(mapping.values())<=B
    return len(set(mapping.values()))==len(A),set(mapping.values())==B

def enumerate_integer(n):
    assert n>=0
    return -(n//2) if n%2==0 else n//2+1

def index_of_integer(z):
    return -2*z if z<=0 else 2*z-1

def main():
    A={1,3,5}; B={3,4,5}; U=set(range(1,7))
    assert len(powerset(A))==8
    assert len(powerset(set()))==1
    assert A|B=={1,3,4,5}
    assert A&B=={3,5}
    assert A^B=={1,4}
    assert U-(A|B)==(U-A)&(U-B)
    assert U-(A&B)==(U-A)|(U-B)
    assert len(set(product(A,B)))==9
    D=set(range(-2,3)); C={0,1,4,9}
    mapping={n:n*n for n in D}
    assert classify(mapping,D,C)==(False,False)
    assert {n for n in D if mapping[n] in {0,4}}=={-2,0,2}
    assert classify({},set(),set())==(True,True)
    for n in range(100):
        assert index_of_integer(enumerate_integer(n))==n
    for z in range(-50,51):
        assert enumerate_integer(index_of_integer(z))==z
    print("Power set: 8; union: 4; product: 9; square-map range: [0, 1, 4]")
    print("Finite checks passed; the algebraic inverse proves the infinite bijection.")

if __name__=="__main__":
    main()
