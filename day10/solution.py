from scipy.optimize import linear_sum_assignment as A
from math import prod
def f(g):
 P={complex(c,r):v for r,l in enumerate(g.split())for c,v in enumerate(l)if v!='#'}
 R,S=[p for p in P if P[p]=='@'],[p for p in P if P[p]=='S']
 def b(s):
  d={s:0};q=[s]
  for u in q:
   for v in(u+1,u-1,u+1j,u-1j):
    if v in P and v not in d:d[v]=d[u]+1;q+=[v]
  return[d.get(t,1e9)for t in S]
 M=[b(r)for r in R];return sum(M[i][j]for i,j in zip(*A(M)))
print(prod(map(f,open(0).read().split('\n\n'))))
