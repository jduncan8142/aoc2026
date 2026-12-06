from collections import defaultdict as D
E=D(set)
for l in open(0):
 a,r=l.strip().split('-')
 for b in r.split(','):E[a].add(b);E[b].add(a)
def f(s):
 d={s:0};q=[s]
 for u in q:
  for v in E[u]-d.keys():d[v]=d[u]+1;q+=[v]
 return d
C=[f(c)for c in E if len(E[c])<3]
print(*{v for v in E if len({d[v]for d in C})<2})
