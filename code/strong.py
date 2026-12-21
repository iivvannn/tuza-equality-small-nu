import sys, itertools, networkx as nx
exec(open('/tmp/tuza/tuza.py').read().split('from collections')[0])
cnt=0; bad=0
for line in sys.stdin:
    G=nx.from_graph6_bytes(line.strip().encode())
    nu,tau,nt=nu_tau(G)
    if not nt or tau!=2*nu: continue
    cnt+=1
    T=tris(G); H=nx.Graph(); H.add_nodes_from(range(len(T)))
    E=[set(frozenset(p) for p in itertools.combinations(t,2)) for t in T]
    for i,j in itertools.combinations(range(len(T)),2):
        if E[i]&E[j]: H.add_edge(i,j)
    ok=True
    for comp in nx.connected_components(H):
        V=set(v for i in comp for v in T[i]); ed=set().union(*(E[i] for i in comp))
        if not (len(V) in (4,5) and len(ed)==len(V)*(len(V)-1)//2): ok=False
    if not ok: bad+=1; print("NO", line.strip())
print("igualdad",cnt,"sin la forma fuerte",bad)
