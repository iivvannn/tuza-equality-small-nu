# Para cada grafo de igualdad H: toda arista e contenida en algún K4/K5 de H
# admite una cubierta mínima que la contiene. (Necesario para la caracterización entre componentes.)
import sys, itertools, networkx as nx
src=open('/tmp/tz/eqcheck_c.py').read()
pre=src.split("bad=0; tot=0")[0]
exec(pre)
from pysat.examples.rc2 import RC2
from pysat.formula import WCNF
def tau_forced(G,f):
    T=[t for t in itertools.combinations(G.nodes(),3) if G.has_edge(t[0],t[1]) and G.has_edge(t[0],t[2]) and G.has_edge(t[1],t[2])]
    E={frozenset(e):i+1 for i,e in enumerate(G.edges())}
    w=WCNF()
    for t in T: w.append([E[frozenset(p)] for p in itertools.combinations(t,2)])
    w.append([E[frozenset(f)]])
    for v in E.values(): w.append([-v],weight=1)
    r=RC2(w); r.compute(); return r.cost
bad=0; tot=0; edges_checked=0
for line in open(eq_file):
    line=line.rstrip('\n')
    if not line.strip(): continue
    tot+=1
    inner,types=[x.strip() for x in line.split('|')]
    G=nx.Graph(); G.add_nodes_from(range(nS)); G.add_edges_from(tuple(e) for e in P)
    for e in inner.split(','):
        if e: G.add_edge(int(e[0]),int(e[1]))
    nxt=nS
    for ty in types.split(';'):
        if not ty: continue
        edges,mult=ty[1:].split(']x')
        es=[(int(e[0]),int(e[1])) for e in edges.split(',') if e]
        c=2*k+1 if mult=='*' else int(mult)
        verts=sorted(set(v for e in es for v in e))
        for _ in range(c):
            for u in verts: G.add_edge(nxt,u)
            nxt+=1
    KE=set()
    for c in nx.find_cliques(G):
        if len(c)>=4:
            for p in itertools.combinations(c,2): KE.add(frozenset(p))
    for e in KE:
        edges_checked+=1
        if tau_forced(G,tuple(e))!=2*k: bad+=1; print('FALLA',line,sorted(e))
print(shape_file,'grafos',tot,'aristas',edges_checked,'fallos',bad)
