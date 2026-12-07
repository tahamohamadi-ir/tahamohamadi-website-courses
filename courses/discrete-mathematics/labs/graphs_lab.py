"""Graph algorithms on finite simple undirected graphs; exact small-case tests."""
from collections import deque
from itertools import combinations, product

def adjacency(n, edges):
    adj=[set() for _ in range(n)]
    for a,b in edges:
        assert 0<=a<n and 0<=b<n and a!=b
        adj[a].add(b); adj[b].add(a)
    return adj

def bfs(adj,s):
    dist={s:0}; q=deque([s])
    while q:
        u=q.popleft()
        for v in sorted(adj[u]):
            if v not in dist:
                dist[v]=dist[u]+1; q.append(v)
    return dist

def dfs(adj,s):
    seen={s}; stack=[s]
    while stack:
        u=stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v); stack.append(v)
    return seen

def components(adj):
    unseen=set(range(len(adj))); blocks=[]
    while unseen:
        block=set(bfs(adj,min(unseen))); blocks.append(block); unseen-=block
    return blocks

def two_color(adj):
    color={}
    for s in range(len(adj)):
        if s in color: continue
        color[s]=0; q=deque([s])
        while q:
            u=q.popleft()
            for v in adj[u]:
                if v not in color:
                    color[v]=1-color[u]; q.append(v)
                elif color[v]==color[u]: return None
    return color

def greedy(adj, order):
    color={}
    for u in order:
        used={color[v] for v in adj[u] if v in color}
        c=0
        while c in used: c+=1
        color[u]=c
    return color

def kruskal(n, edges):
    parent=list(range(n)); size=[1]*n
    def root(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    chosen=[]
    for w,a,b in sorted(edges):
        u,v=root(a),root(b)
        if u!=v:
            if size[u]<size[v]: u,v=v,u
            parent[v]=u; size[u]+=size[v]; chosen.append((w,a,b))
    return chosen

def euler(adj):
    """Return a circuit/trail covering each undirected edge once, or None."""
    n=len(adj)
    if n==0: return None
    active=[u for u in range(n) if adj[u]]
    if not active: return [0]
    odd=[u for u in active if len(adj[u])%2]
    if len(odd) not in (0,2) or not set(active)<=set(bfs(adj,active[0])):
        return None
    rem=[set(v) for v in adj]; stack=[odd[0] if odd else active[0]]; route=[]
    while stack:
        u=stack[-1]
        if rem[u]:
            v=min(rem[u]); rem[u].remove(v); rem[v].remove(u); stack.append(v)
        else: route.append(stack.pop())
    return route[::-1]

def main():
    # Exhaust all 1024 labelled simple graphs on five vertices.
    pairs=list(combinations(range(5),2))
    for mask in range(1<<len(pairs)):
        edges=[e for i,e in enumerate(pairs) if mask>>i&1]
        adj=adjacency(5,edges)
        assert sum(map(len,adj))==2*len(edges)
        assert sum(len(a)%2 for a in adj)%2==0
        brute=any(all(c[u]!=c[v] for u,v in edges) for c in product(range(2),repeat=5))
        coloring=two_color(adj)
        assert (coloring is not None)==brute
        if coloring is not None:
            assert all(coloring[u]!=coloring[v] for u,v in edges)
        colors=greedy(adj,range(5))
        assert all(colors[u]!=colors[v] for u,v in edges)
        assert len(set(colors.values()))<=1+max(map(len,adj))
        # Independent shortest-distance oracle: repeated relaxation.
        for s in range(5):
            dist=[99]*5; dist[s]=0
            for _ in range(4):
                for a,b in edges:
                    dist[a]=min(dist[a],dist[b]+1)
                    dist[b]=min(dist[b],dist[a]+1)
            assert bfs(adj,s)=={u:d for u,d in enumerate(dist) if d<99}
            assert dfs(adj,s)==set(bfs(adj,s))
        blocks=components(adj)
        assert sum(map(len,blocks))==5 and len(set.union(*blocks))==5
        route=euler(adj)
        # Independent edge-usage search, including isolated vertices.
        def exists(u,remaining):
            if not remaining: return True
            return any(exists(b if a==u else a,remaining-{(a,b)})
                       for a,b in remaining if u in (a,b))
        oracle=any(exists(u,set(edges)) for u in range(5))
        assert (route is not None)==oracle
        if route is not None:
            used=[tuple(sorted(e)) for e in zip(route,route[1:])]
            assert sorted(used)==sorted(edges)
    # Independent exhaustive MST comparison on all connected 4-vertex graphs.
    pairs=list(combinations(range(4),2))
    for mask in range(1<<len(pairs)):
        weighted=[(i%3+1,a,b) for i,(a,b) in enumerate(pairs) if mask>>i&1]
        if len(components(adjacency(4,[(a,b) for _,a,b in weighted])))!=1: continue
        weights=[sum(w for w,_,_ in es) for es in combinations(weighted,3)
                 if len(components(adjacency(4,[(a,b) for _,a,b in es])))==1]
        got=kruskal(4,weighted)
        assert len(got)==3 and sum(w for w,_,_ in got)==min(weights)
    adj=adjacency(4,[(0,1),(1,2),(2,3)])
    assert len(set(greedy(adj,[0,3,1,2]).values()))==3
    assert len(set(two_color(adj).values()))==2
    print("1024 graphs: handshaking, BFS, bipartiteness, Euler trails and greedy bounds verified.")
    print("Kruskal checked against exhaustive spanning-tree minima on connected four-vertex graphs.")

if __name__=="__main__":
    main()
