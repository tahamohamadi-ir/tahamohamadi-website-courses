"""Enumerate finite propositional assignments; examples do not prove infinite claims."""
from itertools import product

def main():
    rows=list(product((False,True),repeat=2))
    print("p q AND OR IMPLIES XOR")
    for p,q in rows:
        imp=(not p) or q
        xor=p != q
        print(*(int(v) for v in (p,q,p and q,p or q,imp,xor)))
        assert (not (p and q)) == ((not p) or (not q))
        assert imp == ((not p) or q)
        assert imp == (q or not p)  # contrapositive: not q implies not p
        assert xor == ((p and not q) or (not p and q))
    assert sum(p != q for p,q in rows)==2
    assert len(list(product((False,True),repeat=4)))==16
    for m,n in product(range(-10,11),repeat=2):
        assert (2*m+1)*(2*n+1)==2*(2*m*n+m+n)+1
    print("All finite checks passed; algebraic proof covers all integers.")

if __name__=="__main__":
    main()
