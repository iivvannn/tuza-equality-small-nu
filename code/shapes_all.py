import itertools, networkx as nx, sys
from networkx.algorithms.isomorphism import GraphMatcher
def inc(T):
    G=nx.Graph()
    for i,t in enumerate(T):
        G.add_node(('t',i),kind='t')
        for v in t: G.add_node(('v',v),kind='v'); G.add_edge(('t',i),('v',v))
    return G
ALLOWDISC=True
def shapes(k):
    cur=[[(0,1,2)]]
    for step in range(1,k):
        nxt=[]
        for T in cur:
            V=sorted(set(v for t in T for v in t)); n=len(V)
            P={frozenset(p) for t in T for p in itertools.combinations(t,2)}
            for r in ((0,1,2,3) if ALLOWDISC else (1,2,3)):
                for old in itertools.combinations(V,r):
                    if any(frozenset(p) in P for p in itertools.combinations(old,2)): continue
                    t=tuple(sorted(list(old)+list(range(n,n+3-r))))
                    nxt.append(T+[t])
        # dedupe
        uniq=[]; gs=[]
        for T in nxt:
            g=inc(T)
            if any(nx.is_isomorphic(g,h,node_match=lambda a,b:a['kind']==b['kind']) for h in gs): continue
            uniq.append(T); gs.append(g)
        cur=uniq
    return cur
if __name__=='__main__':
    k=int(sys.argv[1])
    for T in shapes(k):
        n=1+max(max(t) for t in T)
        print(n, ' '.join(f'{a},{b},{c}' for a,b,c in T))
