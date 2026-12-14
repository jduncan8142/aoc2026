import re,heapq
R={n:(a.split(),b.split())for n,a,b in re.findall(r'"(.)":\s+(\S+(?:\n\S+)*)\s+(\S+(?:\n\S+)*)',open(0).read())}
def up(g,pc):
 G=len(g);S=pc[g[0][0]][0];A={};L={}
 for r in range(G):
  for c in range(G):
   _,P,D=pc[g[r][c]]
   for(i,j),v in D.items():A.setdefault((r,c,i),[]).append(((r,c,j),v))
   for k,p in enumerate(P):L[r,c,*p]=k
 for(r,c,s,o),k in L.items():
  for t,(y,x)in((1,(r+1,c)),(3,(r,c+1))):
   if s==t and(y,x,t-1,o)in L:a,b=(r,c,k),(y,x,L[y,x,t-1,o]);A.setdefault(a,[]).append((b,1));A.setdefault(b,[]).append((a,1))
 O=sorted(((s,[c,c,r,r][s]*S+o),(r,c,k))for(r,c,s,o),k in L.items()if[r,G-1-r,c,G-1-c][s]==0);I={n:i for i,(_,n)in enumerate(O)};D={}
 for i,(_,s)in enumerate(O):
  d={s:0};h=[(0,s)]
  while h:
   x,u=heapq.heappop(h)
   if x==d[u]:
    for v,w in A.get(u,[]):
     if x+w<d.get(v,1e99):d[v]=x+w;heapq.heappush(h,(x+w,v))
  D|={(i,I[v]):x for v,x in d.items()if v in I and v!=s}
 K=sorted({i for i,_ in D});J={k:n for n,k in enumerate(K)}
 return G*S,[O[k][0]for k in K],{(J[i],J[j]):v for(i,j),v in D.items()}
pc={'.':(1,[(s,0)for s in range(4)],{(i,j):0 for i in range(4)for j in range(4)if i-j}),'#':(1,[],{})}
pc={X:up(m,pc)for X,(_,m)in R.items()}
for _ in range(9):pc={X:up(t,pc)for X,(t,_)in R.items()}
_,P,D=pc['T'];print(min(v for(i,j),v in D.items()if P[i][0]==2<P[j][0]))
