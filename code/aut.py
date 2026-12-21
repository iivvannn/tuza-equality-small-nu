import sys, itertools
# lee fichero de forma (formato tz) y añade automorfismos al final
L=open(sys.argv[1]).read().split('\n')
k,nS,b=map(int,L[0].split()); T=[tuple(map(int,l.split())) for l in L[1:1+k]]
Ts={frozenset(t) for t in T}
auts=[]
# backtracking: permutaciones que preservan el conjunto de triangulos
def bt(p,used):
    i=len(p)
    if i==nS:
        if {frozenset(p[v] for v in t) for t in T}==Ts: auts.append(list(p))
        return
    for v in range(nS):
        if v in used: continue
        p.append(v)
        ok=True
        for t in T:
            if all(x<=i for x in t):
                if frozenset(p[x] for x in t) not in Ts: ok=False;break
        if ok: bt(p,used|{v})
        p.pop()
bt([],frozenset())
print('\n'.join(L[:1+k])); print(len(auts))
for a in auts: print(' '.join(map(str,a)))
