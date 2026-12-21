# Reconstruye cada grafo de igualdad (con CAP clones para 'many') y comprueba:
# (a) nu = k y tau = 2k con solver independiente (MaxSAT), (b) contiene K4/K5 disjuntos en aristas con peso k.
import json, sys, itertools, networkx as nx
sys.path.insert(0,'/tmp/tz')
from search import shape
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
def nu_tau(G):
    T=[t for t in itertools.combinations(G.nodes(),3) if G.has_edge(t[0],t[1]) and G.has_edge(t[0],t[2]) and G.has_edge(t[1],t[2])]
    E={frozenset(e):i+1 for i,e in enumerate(G.edges())}
    w=WCNF()
    for t in T: w.append([E[frozenset(p)] for p in itertools.combinations(t,2)])
    for v in E.values(): w.append([-v],weight=1)
    r=RC2(w); r.compute(); tau=r.cost
    w=WCNF()
    for e,i in E.items():
        ts=[j+1 for j,t in enumerate(T) if e<=set(t)]
        for a,b in itertools.combinations(ts,2): w.append([-a,-b])
    for j in range(len(T)): w.append([j+1],weight=1)
    r=RC2(w); r.compute(); return len(T)-r.cost, tau
def blocks_weight(G):
    B=[]
    for c in nx.find_cliques(G):
        for kk in (4,5):
            if len(c)>=kk:
                for s in itertools.combinations(c,kk): B.append((frozenset(s),kk-3))
    B=list(set(B)); E=[frozenset(frozenset(p) for p in itertools.combinations(s,2)) for s,_ in B]
    best=0
    def dfs(i,used,val):
        nonlocal best
        best=max(best,val)
        for j in range(i,len(B)):
            if not E[j]&used: dfs(j+1,used|E[j],val+B[j][1])
    dfs(0,frozenset(),0); return best
d=json.load(open(sys.argv[1])); k=d['k']; T,nS=shape(d['shape'])
P={frozenset(p) for t in T for p in itertools.combinations(t,2)}
bad=0
for inner,chosen in d['eq']:
    G=nx.Graph(); G.add_nodes_from(range(nS)); G.add_edges_from(tuple(e) for e in P); G.add_edges_from(tuple(e) for e in inner)
    nxt=nS
    for ind,o in chosen:
        c=2*k+1 if o=='many' else o
        verts=sorted(set(v for e in ind for v in e))
        for _ in range(c):
            for u in verts: G.add_edge(nxt,u)
            nxt+=1
    nu,tau=nu_tau(G); bw=blocks_weight(G)
    ok = nu==k and tau==2*k and bw>=k
    if not ok: bad+=1
    print('OK ' if ok else 'MAL', 'nu',nu,'tau',tau,'pesoK4K5',bw, inner, chosen)
print('total',len(d['eq']),'fallos',bad)
