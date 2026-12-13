g=open(0).read().split();H,W=len(g),len(g[0])
S={'|':'UD','-':'LR','F':'DR','7':'DL','L':'UR','J':'UL'};V=dict(zip(S,[2,3,5,7,11,13]))
D={'U':(-1,0,'D'),'D':(1,0,'U'),'L':(0,-1,'R'),'R':(0,1,'L')}
C={(r,c):{g[r][c]}if g[r][c]in S else set(S)for r in range(H)for c in range(W)if g[r][c]!='#'}
ch=1
while ch:
 ch=0
 for p,s in C.items():
  for t in[*s]:
   for d,(a,b,o)in D.items():
    n=C.get((p[0]+a,p[1]+b),{'x'})
    if not any((o in S.get(u,''))==(d in S[t])for u in n):s.discard(t);ch=1;break
print(sum(V[min(s)]*(1+r+1000*c)for(r,c),s in C.items()if len(s)==1))
