"""Exact finite relations; Warshall validated against independent graph search."""
from itertools import product, combinations

def properties(A,R):
    return (
        all((a,a) in R for a in A),
        all((b,a) in R for a,b in R),
        all(a==b or (b,a) not in R for a,b in R),
        all((a,c) in R for a,b in R for d,c in R if b==d),
    )

def compose(R,S):
    """S after R."""
    return {(a,c) for a,b in R for d,c in S if b==d}

def warshall(A,R,reflexive=False):
    A=tuple(A)
    W=[[((a,b) in R) or (reflexive and a==b) for b in A] for a in A]
    for k in range(len(A)):
        for i in range(len(A)):
            for j in range(len(A)):
                W[i][j]=W[i][j] or (W[i][k] and W[k][j])
    return {(a,b) for i,a in enumerate(A) for j,b in enumerate(A) if W[i][j]}

def search_closure(A,R,reflexive=False):
    result=set()
    for a in A:
        seen={a} if reflexive else set()
        todo=[b for x,b in R if x==a]
        while todo:
            b=todo.pop()
            if b in seen:
                continue
            seen.add(b)
            todo.extend(c for x,c in R if x==b)
        result.update((a,b) for b in seen)
    return result

def covers(A,R):
    assert all(properties(A,R)[i] for i in (0,2,3))
    return {(a,b) for a,b in R if a!=b and not any(
        c!=a and c!=b and (a,c) in R and (c,b) in R for c in A)}

def partition_relation(blocks):
    return {(a,b) for block in blocks for a in block for b in block}

def partitions(items):
    if not items:
        yield ()
        return
    a,*rest=items
    for p in partitions(rest):
        yield (frozenset({a}),)+p
        for i,block in enumerate(p):
            yield p[:i]+(block|{a},)+p[i+1:]

def main():
    A=(0,1,2)
    pairs=list(product(A,repeat=2))
    for mask in range(1<<len(pairs)):
        R={e for i,e in enumerate(pairs) if mask>>i&1}
        for refl in (False,True):
            W=warshall(A,R,refl)
            assert W==search_closure(A,R,refl)
            assert R<=W and properties(A,W)[3]
            if refl:
                assert properties(A,W)[0]
        if all(properties(A,R)[i] for i in (0,2,3)):
            assert warshall(A,covers(A,R),True)==R
    for n,bell in enumerate((1,1,2,5,15,52)):
        ps=list(partitions(list(range(n))))
        assert len(ps)==bell
        for p in ps:
            R=partition_relation(p)
            rf,sy,_,tr=properties(range(n),R)
            assert rf and sy and tr
            assert len(R)==sum(len(b)**2 for b in p)
    D=(1,2,3,4,6,12)
    R={(a,b) for a in D for b in D if b%a==0}
    assert len(covers(D,R))==7
    assert len(warshall(D,covers(D,R),True))==len(R)
    for n in range(5):
        P=tuple(frozenset(i for i in range(n) if k>>i&1) for k in range(1<<n))
        R={(a,b) for a in P for b in P if a<=b}
        assert len(covers(P,R))==(n*2**(n-1) if n else 0)
    print("All 512 relations on three vertices verified against independent reachability.")
    print("Bell(4)=15; divisor-of-12 covers=7; power-set-3 covers=12.")

if __name__=="__main__":
    main()
