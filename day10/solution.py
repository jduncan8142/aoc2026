from scipy.optimize import linear_sum_assignment as A
from math import prod
from heapq import*
def f(g):
 P={complex(c,r):v for r,l in enumerate(g.split())for c,v in enumerate(l)if v!='#'}
 R,S=[p for p in P if P[p]=='@'],[p for p in P if P[p]=='S']
 def b(s):
  d={s:0};q=[s]
  for u in q:
   for v in(u+1,u-1,u+1j,u-1j):
    if v in P and v not in d:d[v]=d[u]+1;q+=[v]
  return d
 M=[[b(r).get(t,1e9)for t in S]for r in R];H={};[H.update(b(s))for s in S]
 h=lambda u:max(H[x]for x in u);s=tuple(R);d={s:0};Q=[(h(s),0,id(s),s)]
 while 1:
  _,c,_,u=heappop(Q)
  if all(P[x]=='S'for x in u):return sum(M[i][j]for i,j in zip(*A(M))),c
  if c==d[u]:
   for m in(1,-1,1j,-1j):
    v=tuple(x+m if x+m in P else x for x in u)
    if c+1<d.get(v,1e9):d[v]=c+1;heappush(Q,(c+1+h(v),c+1,id(v),v))
print(*map(prod,zip(*map(f,open(0).read().split('\n\n')))),sep='\n')
