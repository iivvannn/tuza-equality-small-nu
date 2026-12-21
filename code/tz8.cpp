// Busqueda exhaustiva Tuza nu=k, empaquetamiento conexo. Misma logica que search.py.
// Entrada (stdin): k nS bound ; luego k lineas "a b c" (triangulos del empaquetamiento).
#include <bits/stdc++.h>
using namespace std;
typedef bitset<768> BS;
int k,nS,bnd,CAP;
vector<array<int,3>> PT;
int eidS[16][16]; bool isP[16][16];
long long cInner=0,cLeaves=0,cCounter=0,cEq=0;
vector<BS> tris; // triangulos actuales
// nu>k ?
bool nuGo(const vector<BS>&T,int start,BS used,int cnt){
  if(cnt>k) return true;
  for(int j=start;j<(int)T.size();j++) if((T[j]&used).none()){ if(nuGo(T,j+1,used|T[j],cnt+1)) return true; }
  return false;
}
bool nuGt(const vector<BS>&T){ return nuGo(T,0,BS(),0); }
bool hsLe(const vector<BS>&T,int b){
  if(T.empty()) return true; if(b<=0) return false;
  const BS&t=T[0];
  for(int e=t._Find_first(); e<(int)t.size(); e=t._Find_next(e)){
    vector<BS> R; R.reserve(T.size());
    for(auto&x:T) if(!x[e]) R.push_back(x);
    if(hsLe(R,b-1)) return true;
  }
  return false;
}
bool adj[16][16];
struct Type{ vector<pair<int,int>> ind; vector<int> verts; bool hasTri=false; };
vector<Type> types;
// --- nu rapido ---
int Pidx[16][16]; int nP=0; int PeA[64],PeB[64];
unordered_map<int,int> bestA; // mascara de aristas de P libres -> max |A|
vector<pair<int,int>> chosenTC; // (tipo, copias) elegidos
vector<int> typeMask; // mascara de aristas de P de cada tipo
int pendTarget; int clEdges[64][16]; int clCnt[64]; // por (tipo elegido, copia): mascara de vertices usados
bool pendGo(int U, int need, int start){
  if(need<=0) return true;
  if(__builtin_popcount(U>>start)<need) return false;
  for(int e=start;e<nP;e++){
    if(!(U>>e&1)) continue;
    if(__builtin_popcount(U>>(e+1))>=need && pendGo(U,need,e+1)) {} // (se prueba despues)
    // asignar e a alguna copia
    int a=PeA[e], b=PeB[e];
    for(size_t q=0;q<chosenTC.size();q++){
      if(!(typeMask[chosenTC[q].first]>>e&1)) continue;
      int c=chosenTC[q].second;
      bool usedEmpty=false;
      for(int j=0;j<c;j++){
        int &vm=clEdges[q][j];
        if(vm==0){ if(usedEmpty) continue; usedEmpty=true; }
        if(vm>>a&1 || vm>>b&1) continue;
        vm|=1<<a|1<<b;
        bool ok=pendGo(U,need-1,e+1);
        vm&=~(1<<a|1<<b);
        if(ok) return true;
      }
    }
    return false; // la arista e o se asigna aqui o se salta: el salto se explora abajo
  }
  return false;
}
bool pend(int U,int need){
  // version correcta: recursion que salta o asigna cada arista
  return need<=0;
}
bool pendRec(int U,int need,int e){
  if(need<=0) return true;
  if(e>=nP) return false;
  int rem=__builtin_popcount(U>>e); if(rem<need) return false;
  if(U>>e&1){
    int a=PeA[e], b=PeB[e];
    for(size_t q=0;q<chosenTC.size();q++){
      if(!(typeMask[chosenTC[q].first]>>e&1)) continue;
      int c=chosenTC[q].second; bool usedEmpty=false;
      for(int j=0;j<c;j++){
        int &vm=clEdges[q][j];
        if(vm==0){ if(usedEmpty) continue; usedEmpty=true; }
        if(vm>>a&1 || vm>>b&1) continue;
        vm|=1<<a|1<<b; bool ok=pendRec(U,need-1,e+1); vm&=~(1<<a|1<<b);
        if(ok) return true;
      }
    }
  }
  return pendRec(U,need,e+1);
}
vector<pair<int,int>> bestL;
bool nuFastGt(){
  int cov=0; for(auto&q:chosenTC) cov|=typeMask[q.first];
  for(auto&kv:bestL){ if(kv.second+__builtin_popcount(kv.first&cov)<k+1) continue; int need=k+1-kv.second; if(need<=0) return true;
    for(size_t q=0;q<chosenTC.size();q++) for(int j=0;j<16;j++) clEdges[q][j]=0;
    if(pendRec(kv.first,need,0)) return true; }
  return false;
}
vector<string> eqlog; string innerStr;
void dfsT(size_t i, vector<BS>&T, BS forced, int ebase, string chosen){
  if(i==types.size()){
    cLeaves++;
    vector<BS> rest; for(auto&t:T) if((t&forced).none()) rest.push_back(t);
    int f=forced.count();
    if(f>bnd || !hsLe(rest,bnd-f)){ cCounter++; if(cCounter<=5) printf("CONTRAEJEMPLO inner=%s tipos=%s\n",innerStr.c_str(),chosen.c_str()); }
    else if(f>=2*k || !hsLe(rest,2*k-1-f)){ cEq++; eqlog.push_back(innerStr+" | "+chosen); }
    return;
  }
  const Type&ty=types[i]; int s=ty.ind.size();
  dfsT(i+1,T,forced,ebase,chosen);
#ifndef NODOM
  if(!ty.hasTri){ bool allF=true; for(auto&e:ty.ind) if(!forced[eidS[e.first][e.second]]) {allF=false;break;} if(allF) return; }
#endif
  for(int o=1;o<=s;o++){ // o==s significa 'many'
    int c=o; size_t old=T.size(); int e0=ebase;
    for(int j=0;j<c;j++){
      int xb[16]; for(int v:ty.verts) xb[v]=e0++;
      for(auto&e:ty.ind){ BS b; b[eidS[e.first][e.second]]=1; b[xb[e.first]]=1; b[xb[e.second]]=1; T.push_back(b);}
    }
    if(e0>768){fprintf(stderr,"overflow\n");exit(1);}
    chosenTC.push_back({(int)i,c});
    bool gt=nuFastGt();
#ifdef CHECKNU
    if(gt!=nuGt(T)){fprintf(stderr,"DISCREPANCIA NU\n");exit(2);}
#endif
    if(!gt){
      BS fo=forced; string ch=chosen+"["; for(auto&e:ty.ind) ch+=to_string(e.first)+to_string(e.second)+",";
      ch+= (o==s? string("]x*;") : "]x"+to_string(o)+";");
      if(o==s) for(auto&e:ty.ind) fo[eidS[e.first][e.second]]=1;
      dfsT(i+1,T,fo,e0,ch);
    }
    chosenTC.pop_back();
    T.resize(old);
  }
}
vector<pair<int,int>> O;
vector<vector<int>> AUT; // automorfismos de la forma
bool isCanonical(){
  // la configuracion interior (como vector de bits sobre O en orden) debe ser lexicograficamente maxima en su orbita
  int m=O.size();
  vector<int> cur(m); for(int i=0;i<m;i++) cur[i]=adj[O[i].first][O[i].second];
  for(auto&p:AUT){
    vector<int> img(m);
    for(int i=0;i<m;i++){ int a=p[O[i].first], b=p[O[i].second]; img[i]=adj[a][b]; }
    // img[i] = bit de la arista O[i] en la configuracion permutada^-1; comparar
    if(img>cur) return false;
  }
  return true;
}
long long NJ=1,JB=0,innerCounter=0; bool COUNTONLY=false;
void processInner(){
  if(!isCanonical()) return;
  long long my=innerCounter++; if(my%NJ!=JB) return; if(COUNTONLY){cInner++; return;}
  // triangulos en S
  vector<BS> base;
  for(int a=0;a<nS;a++)for(int b=a+1;b<nS;b++)for(int c=b+1;c<nS;c++) if(adj[a][b]&&adj[a][c]&&adj[b][c]){
    BS t; t[eidS[a][b]]=1;t[eidS[a][c]]=1;t[eidS[b][c]]=1; base.push_back(t);}
  cInner++;
  types.clear();
  for(int N=1;N<(1<<nS);N++){
    if(__builtin_popcount(N)<2) continue;
    Type ty; bool ok=true; int cov=0;
    for(int a=0;a<nS&&ok;a++) if(N>>a&1) for(int b=a+1;b<nS;b++) if(N>>b&1) if(adj[a][b]){ if(!isP[a][b]) {ok=false;break;} ty.ind.push_back({a,b}); cov|=1<<a|1<<b; }
    if(!ok||ty.ind.empty()||cov!=N) continue;
    for(int a=0;a<nS;a++) if(N>>a&1) ty.verts.push_back(a);
    { int m=ty.verts.size(); for(int x=0;x<m&&!ty.hasTri;x++)for(int y=x+1;y<m&&!ty.hasTri;y++)for(int z=y+1;z<m;z++){int a=ty.verts[x],b=ty.verts[y],c=ty.verts[z]; if(adj[a][b]&&adj[a][c]&&adj[b][c]){ty.hasTri=true;break;}} }
    types.push_back(ty);
  }
  // bestA: empaquetamientos de triangulos de S
  { vector<pair<int,int>> ST; // (mascara P usada, ignorar) usamos BS base
    vector<int> tP; vector<BS> tb;
    for(int a=0;a<nS;a++)for(int b=a+1;b<nS;b++)for(int c=b+1;c<nS;c++) if(adj[a][b]&&adj[a][c]&&adj[b][c]){
      int m=0; if(isP[a][b]) m|=1<<Pidx[a][b]; if(isP[a][c]) m|=1<<Pidx[a][c]; if(isP[b][c]) m|=1<<Pidx[b][c];
      BS t; t[eidS[a][b]]=1;t[eidS[a][c]]=1;t[eidS[b][c]]=1; tP.push_back(m); tb.push_back(t);}
    bestA.clear(); int full=(1<<nP)-1;
    function<void(int,BS,int,int)> go=[&](int st,BS used,int pm,int cnt){
      int U=full&~pm; auto it=bestA.find(U); if(it==bestA.end()||it->second<cnt) bestA[U]=cnt;
      for(int j=st;j<(int)tb.size();j++) if((tb[j]&used).none()) go(j+1,used|tb[j],pm|tP[j],cnt+1);
    };
    go(0,BS(),0,0);
    bestL.clear();
    for(auto&a:bestA){ bool dom=false;
      for(auto&b:bestA){ if(&a==&b) continue; if((a.first&~b.first)==0 && a.second<=b.second && (a.first!=b.first || a.second<b.second)) {dom=true;break;} }
      if(!dom) bestL.push_back(a); }
  }
  stable_sort(types.begin(),types.end(),[](const Type&a,const Type&b){return a.ind.size()>b.ind.size();});
  typeMask.clear(); for(auto&ty:types){ int m=0; for(auto&e:ty.ind) m|=1<<Pidx[e.first][e.second]; typeMask.push_back(m);} 
  chosenTC.clear();
  innerStr=""; for(auto&p:O) if(adj[p.first][p.second]) innerStr+=to_string(p.first)+to_string(p.second)+",";
  dfsT(0,base,BS(),64,"");
}
bool innerValid(){
  vector<BS> base;
  for(int a=0;a<nS;a++)for(int b=a+1;b<nS;b++)for(int c=b+1;c<nS;c++) if(adj[a][b]&&adj[a][c]&&adj[b][c]){
    if(!isP[a][b]&&!isP[a][c]&&!isP[b][c]) return false;
    BS t; t[eidS[a][b]]=1;t[eidS[a][c]]=1;t[eidS[b][c]]=1; base.push_back(t);}
  return !nuGt(base);
}
int PFX=0; long long JOB=0;
void dfsInner(size_t i){
  if(i==O.size()){ processInner(); return; }
  if((int)i<PFX){
    if(((JOB>>i)&1)==0){ dfsInner(i+1); return; }
    auto p=O[i]; adj[p.first][p.second]=adj[p.second][p.first]=1;
    if(innerValid()) dfsInner(i+1);
    adj[p.first][p.second]=adj[p.second][p.first]=0; return;
  }
  dfsInner(i+1);
  auto p=O[i]; adj[p.first][p.second]=adj[p.second][p.first]=1;
  if(innerValid()) dfsInner(i+1);
  adj[p.first][p.second]=adj[p.second][p.first]=0;
}
int main(int argc,char**argv){
  if(argc>3){ NJ=atoll(argv[2]); JB=atoll(argv[3]); } if(argc>4) COUNTONLY=true;
  scanf("%d %d %d",&k,&nS,&bnd); CAP=2*k+1;
  for(int i=0;i<k;i++){int a,b,c;scanf("%d %d %d",&a,&b,&c);PT.push_back({a,b,c});}
  int id=0; for(int a=0;a<nS;a++)for(int b=a+1;b<nS;b++){eidS[a][b]=eidS[b][a]=id++;}
  for(auto&t:PT){ int v[3]={t[0],t[1],t[2]}; for(int x=0;x<3;x++)for(int y=x+1;y<3;y++){isP[v[x]][v[y]]=isP[v[y]][v[x]]=1;adj[v[x]][v[y]]=adj[v[y]][v[x]]=1;}}
  for(int a=0;a<nS;a++)for(int b=a+1;b<nS;b++) if(!isP[a][b]) O.push_back({a,b}); else {Pidx[a][b]=Pidx[b][a]=nP; PeA[nP]=a; PeB[nP]=b; nP++;}
  int na; if(scanf("%d",&na)==1){ for(int i=0;i<na;i++){ vector<int> p(nS); for(int j=0;j<nS;j++) if(scanf("%d",&p[j])!=1) return 1; AUT.push_back(p);} }
  if(!innerValid()){printf("empaquetamiento base invalido\n");return 0;}
  dfsInner(0);
  printf("RESULT k=%d bound=%d inner=%lld leaves=%lld counter=%lld eq=%lld\n",k,bnd,cInner,cLeaves,cCounter,cEq);
  FILE*f=fopen(argc>1?argv[1]:"eq.txt","w"); for(auto&s:eqlog) fprintf(f,"%s\n",s.c_str()); fclose(f);
}
