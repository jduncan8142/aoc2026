import re
P=[(int(x),m,c,int(y or 0))for x,m,c,y in re.findall(r'acc = (?:acc \+ )?(-?\d+)( - acc)?(?: if acc (.) (-?\d+))?',open(0).read())]
a=2026;T=[(a,a)];B=10**30
for x,m,c,y in P:a=(x-a if m else a+x)if not c or(a<y if c=='<'else a>y)else a
for x,m,c,y in P[::-1]:
 C=(-B,y-1)if c=='<'else(y+1,B)if c else(-B,B);N=[];T,M=[],T
 for l,h in M:g=(x-h,x-l)if m else(l-x,h-x);N+=[(max(g[0],C[0]),min(g[1],C[1])),(l,min(h,C[0]-1)),(max(l,C[1]+1),h)]
 for l,h in sorted(p for p in N if p[0]<=p[1]):
  if T and l<=T[-1][1]+1:T[-1]=(T[-1][0],max(T[-1][1],h))
  else:T+=[(l,h)]
print(a,sum(h-l+1 for l,h in T))
