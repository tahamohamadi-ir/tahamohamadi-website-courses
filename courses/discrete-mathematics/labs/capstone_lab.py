"""Independent exact reference checks for both original capstones."""
from collections import deque
from itertools import combinations, product
from fractions import Fraction

DUR=dict(A=2,B=3,C=4,D=2,E=3,F=1)
EDGES=[("A","C"),("A","D"),("B","D"),("C","E"),("D","E"),("E","F")]
ITEMS=[(2,3),(3,4),(4,6),(5,8)]

def schedule(dur,edges):
    if any(d<=0 for d in dur.values()):
        raise ValueError("positive durations required")
    pred={v:[] for v in dur}; succ={v:[] for v in dur}
    for u,v in set(edges):
        if u not in dur or v not in dur: raise ValueError("unknown vertex")
        pred[v].append(u); succ[u].append(v)
    indeg={v:len(pred[v]) for v in dur}
    q=deque(v for v in dur if not indeg[v]); order=[]
    while q:
        u=q.popleft(); order.append(u)
        for v in succ[u]:
            indeg[v]-=1
            if indeg[v]==0:q.append(v)
    if len(order)!=len(dur):raise ValueError("cycle")
    es={}; ef={}
    for v in order:
        es[v]=max((ef[u] for u in pred[v]),default=0); ef[v]=es[v]+dur[v]
    total=max(ef.values(),default=0); ls={}; lf={}
    for v in reversed(order):
        lf[v]=min((ls[u] for u in succ[v]),default=total); ls[v]=lf[v]-dur[v]
    return total,es,ef,ls,lf,order

def path_oracle(dur,edges):
    adj={u:[] for u in dur}
    for u,v in edges:adj[u].append(v)
    def paths(u):
        yield dur[u]
        for v in adj[u]:
            for w in paths(v):yield dur[u]+w
    return max((w for u in dur for w in paths(u)),default=0)

def knapsack(items,W):
    if W<0 or any(w<=0 or v<0 for w,v in items):raise ValueError("invalid input")
    tab=[[0]*(W+1) for _ in range(len(items)+1)]
    for i,(w,v) in enumerate(items,1):
        for c in range(W+1):
            tab[i][c]=max(tab[i-1][c],v+tab[i-1][c-w]) if c>=w else tab[i-1][c]
    picked=[]; c=W
    for i in range(len(items),0,-1):
        if tab[i][c]!=tab[i-1][c]:
            picked.append(i-1); c-=items[i-1][0]
    return tab[-1][W],picked[::-1]

def brute(items,W):
    return max(sum(v for j,(_,v) in enumerate(items) if m>>j&1)
               for m in range(1<<len(items))
               if sum(w for j,(w,_) in enumerate(items) if m>>j&1)<=W)

def greedy(items,W):
    total=0
    for w,v in sorted(items,key=lambda p:Fraction(p[1],p[0]),reverse=True):
        if w<=W:W-=w;total+=v
    return total

def main():
    t,es,ef,ls,lf,o=schedule(DUR,EDGES)
    assert t==10 and [es[v] for v in DUR]==[0,0,2,3,6,9]
    assert [ef[v] for v in DUR]==[2,3,6,5,9,10]
    assert [ls[v]-es[v] for v in DUR]==[0,1,0,1,0,0]
    assert schedule({**DUR,"C":6},EDGES)[0]==12
    try:schedule(DUR,EDGES+[("F","A")])
    except ValueError:pass
    else:raise AssertionError("cycle accepted")
    # All 1024 edge subsets in a fixed topological order on five vertices.
    pairs=list(combinations(range(5),2)); durations={i:i+1 for i in range(5)}
    for mask in range(1<<len(pairs)):
        edges=[e for i,e in enumerate(pairs) if mask>>i&1]
        t,es,ef,ls,lf,o=schedule(durations,edges)
        assert t==path_oracle(durations,edges)
        assert all(ef[u]<=es[v] and lf[u]<=ls[v] for u,v in edges)
        assert all(ls[v]>=es[v] for v in durations)
    assert knapsack(ITEMS,7)==(11,[0,3])
    assert knapsack(ITEMS,6)[0]==9 and greedy(ITEMS,6)==8
    cases=0
    for seq in product(((1,1),(2,3),(3,2),(4,5)),repeat=4):
        for W in range(11):
            value,picked=knapsack(seq,W)
            assert len(picked)==len(set(picked))
            assert sum(seq[j][0] for j in picked)<=W
            assert value==sum(seq[j][1] for j in picked)==brute(seq,W)
            cases+=1
    assert knapsack([],0)==(0,[])
    print(f"1024 ordered DAG edge subsets; {cases} knapsack instances matched independent exact oracles.")
    print("Example makespan 10; capacity 7 optimum 11; capacity 6 greedy counterexample verified.")

if __name__=="__main__":
    main()
