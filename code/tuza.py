import sys, itertools, networkx as nx
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
def tris(G):
    return [t for t in itertools.combinations(G.nodes(),3) if G.has_edge(t[0],t[1]) and G.has_edge(t[0],t[2]) and G.has_edge(t[1],t[2])]
def nu_tau(G):
    T=tris(G)
    if not T: return 0,0,0
    E={frozenset(e):i+1 for i,e in enumerate(G.edges())}
    # tau: min edges hitting every triangle
    w=WCNF()
    for t in T: w.append([E[frozenset(p)] for p in itertools.combinations(t,2)])
    for v in E.values(): w.append([-v],weight=1)
    tau=RC2(w).compute() and None
    r=RC2(w); r.compute(); tau=r.cost
    # nu: max edge-disjoint triangles
    w=WCNF()
    for e,i in E.items():
        ts=[j+1 for j,t in enumerate(T) if e<=set(t)]
        for a,b in itertools.combinations(ts,2): w.append([-a,-b])
    for j in range(len(T)): w.append([j+1],weight=1)
    r=RC2(w); r.compute(); nu=len(T)-r.cost
    return nu,tau,len(T)
from collections import Counter
ext=Counter(); tot=Counter(); bad=0; examples=[]
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode())
    nu,tau,nt=nu_tau(G)
    if nt==0: continue
    tot[nu]+=1
    if tau>2*nu: bad+=1; print("COUNTEREXAMPLE",line.strip())
    if tau==2*nu:
        ext[nu]+=1
        if len(examples)<40: examples.append((line.strip(),nu,tau,G.number_of_edges()))
print("graphs with triangles by nu:",dict(tot))
print("tau=2nu by nu:",dict(ext)); print("violations:",bad)
for e in examples: print(e)
