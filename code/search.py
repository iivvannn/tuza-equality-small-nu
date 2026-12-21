"""
Búsqueda exhaustiva para Tuza con nu = k y empaquetamiento máximo conexo.
Uso: python3 search.py k forma [bound]
  forma: 'single' (k=1), 'bowtie' (k=2), 'path','windmill','cycle' (k=3)
  bound: cota a comprobar para tau (por defecto 2k). Con bound=2k-1 debe ENCONTRAR contraejemplos (control).
"""
import sys, itertools

def shape(name):
    if name=='single':  T=[(0,1,2)]
    elif name=='bowtie': T=[(0,1,2),(0,3,4)]
    elif name=='disj2':  T=[(0,1,2),(3,4,5)]
    elif name=='path':   T=[(0,1,2),(2,3,4),(4,5,6)]
    elif name=='windmill': T=[(0,1,2),(0,3,4),(0,5,6)]
    elif name=='cycle':  T=[(0,1,2),(1,3,4),(2,4,5)]
    else: raise SystemExit('forma desconocida')
    n=1+max(max(t) for t in T)
    return T,n

def run(k, name, bound, verbose=True):
    T,nS=shape(name)
    assert len(T)==k
    P={frozenset(p) for t in T for p in itertools.combinations(t,2)}
    assert len(P)==3*k  # aristas disjuntas
    pairs=[frozenset(p) for p in itertools.combinations(range(nS),2)]
    O=[p for p in pairs if p not in P]
    CAP=2*k+1
    stats=dict(inner=0, leaves=0, counter=0, eq=0)
    found=[]
    for I in range(1<<len(O)):
        inner={O[i] for i in range(len(O)) if I>>i&1}
        ES=P|inner
        # aristas -> bits
        eid={}
        def bit(e):
            if e not in eid: eid[e]=len(eid)
            return 1<<eid[e]
        for e in sorted(ES,key=sorted): bit(e)
        adjS={v:set() for v in range(nS)}
        for e in ES:
            a,b=tuple(e); adjS[a].add(b); adjS[b].add(a)
        triS=[t for t in itertools.combinations(range(nS),3) if t[1] in adjS[t[0]] and t[2] in adjS[t[0]] and t[2] in adjS[t[1]]]
        # todo triangulo debe contener arista de P
        if any(not any(frozenset(p) in P for p in itertools.combinations(t,2)) for t in triS): continue
        base=[sum(bit(frozenset(p)) for p in itertools.combinations(t,2)) for t in triS]
        if nu_gt(base,k): continue
        stats['inner']+=1
        # tipos: N subconjunto de S, aristas inducidas todas en P, sin vértices aislados en lo inducido, >=1 arista
        types=[]
        for r in range(2,nS+1):
            for N in itertools.combinations(range(nS),r):
                ind=[frozenset(p) for p in itertools.combinations(N,2) if frozenset(p) in ES]
                if not ind or any(e not in P for e in ind): continue
                cov=set().union(*ind)
                if cov!=set(N): continue
                types.append(ind)
        # opciones de multiplicidad por tipo: 0, 1..s-1, 'many'
        opts=[]
        for ind in types:
            s=len(ind)
            opts.append([0]+list(range(1,s))+['many'])
        nxt=[len(eid)]  # contador de nuevas aristas (exteriores)
        def clone_tris(ind, c, start):
            # c clones; devuelve triangulos (bitmasks) usando aristas nuevas privadas
            res=[]; e0=start
            for j in range(c):
                # aristas x-u para u en N: bits nuevos
                verts=sorted(set().union(*ind))
                xb={u:1<<(e0+i) for i,u in enumerate(verts)}
                e0+=len(verts)
                for e in ind:
                    a,b=tuple(e)
                    res.append(bit(e)|xb[a]|xb[b])
            return res, e0
        def dfs(i, tris, forced, ebase, chosen):
            if i==len(types):
                stats['leaves']+=1
                rest=[t for t in tris if not t&forced]
                f=bin(forced).count('1')
                if f>bound or not hs_le(rest, bound-f):
                    stats['counter']+=1
                    if len(found)<5: found.append((sorted(map(sorted,inner)),chosen))
                    if verbose and stats['counter']<=5: print('CONTRAEJEMPLO', name, sorted(map(sorted,inner)), chosen, flush=True)
                elif f>=2*k or not hs_le(rest, 2*k-1-f):
                    stats['eq']+=1
                    EQ.append((sorted(map(sorted,inner)),chosen))
                return
            ind=types[i]; s=len(ind)
            for o in opts[i]:
                if o==0:
                    dfs(i+1,tris,forced,ebase,chosen); continue
                c = s if o=='many' else o
                new,e1=clone_tris(ind,c,ebase)
                t2=tris+new
                if nu_gt(t2,k): continue
                fo=forced
                if o=='many':
                    for e in ind: fo|=bit(e)
                dfs(i+1,t2,fo,e1,chosen+[(sorted(map(sorted,ind)),o)])
        dfs(0, base, 0, 64, [])
    return stats, found

EQ=[]
def nu_gt(tris,k):
    # ¿existen k+1 triangulos disjuntos en aristas?
    tris=sorted(set(tris))
    def go(start, used, cnt):
        if cnt>k: return True
        for j in range(start,len(tris)):
            if not tris[j]&used and go(j+1, used|tris[j], cnt+1): return True
        return False
    return go(0,0,0)

def hs_le(tris, b):
    # ¿se cubren todos con <= b aristas?
    if not tris: return True
    if b<=0: return False
    t=tris[0]
    m=t
    while m:
        e=m&-m; m^=e
        if hs_le([x for x in tris if not x&e], b-1): return True
    return False

if __name__=='__main__':
    k=int(sys.argv[1]); name=sys.argv[2]
    bound=int(sys.argv[3]) if len(sys.argv)>3 else 2*k
    st,f=run(k,name,bound)
    print(name,'k=',k,'cota',bound,st)
    import json; json.dump(dict(k=k,shape=name,eq=EQ),open(f'eq_{k}_{name}.json','w'))
