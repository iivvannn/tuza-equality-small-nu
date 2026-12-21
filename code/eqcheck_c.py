# Verificación independiente (MaxSAT + búsqueda de K4/K5) de los casos de igualdad que da tz.cpp
import sys, itertools, networkx as nx
sys.path.insert(0,'/tmp/tz')
exec(open('/tmp/tz/eqcheck.py').read().split("d=json.load")[0])
shape_file, eq_file = sys.argv[1], sys.argv[2]
L=open(shape_file).read().split('\n')
k,nS,_=map(int,L[0].split()); T=[tuple(map(int,l.split())) for l in L[1:1+k]]
P={frozenset(p) for t in T for p in itertools.combinations(t,2)}
bad=0; tot=0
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
    nu,tau=nu_tau(G); bw=blocks_weight(G)
    ok = nu==k and tau==2*k and bw>=k
    bad+= not ok
    if not ok: print('MAL',nu,tau,bw,line)
print(shape_file,'casos de igualdad',tot,'fallos',bad)
