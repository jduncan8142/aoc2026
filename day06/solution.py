import sys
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
a,*C=[c for c in E if len(E[c])<3];A=f(a);m=min(A[c]for c in C);B=f(next(c for c in C if A[c]==m))
P={v:complex(A[v]-B[v]+m,A[v]+B[v]-m)/2 for v in E}
print(*[v for v in E if A[v]==B[v]==m])
x=lambda p,q:(p.conjugate()*q).imag
T=[complex(*map(int,t.split(',')))for t in(sys.argv[1:]or['47,30','29,59','56,35'])]
u,w=P['2']-P['1'],P['3']-P['1'];d=P['2026'if'2026'in P else'7']-P['1']
z=T[0]+(x(d,w)*(T[1]-T[0])+x(u,d)*(T[2]-T[0]))/x(u,w)
print(f'{z.real:g},{z.imag:g}')
