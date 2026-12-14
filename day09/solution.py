import sys;sys.setrecursionlimit(9999)
g=open(0).read().split();Z={complex(c,r):v for r,l in enumerate(g)for c,v in enumerate(l)if v!='#'}
S={'|':'UD','-':'LR','F':'DR','7':'DL','L':'UR','J':'UL'};V=dict(zip(S,[2,3,5,7,11,13]))
K=dict(U=-1j,D=1j,L=-1,R=1);n=lambda p,E,x:[k for k in K.values()if E[2*p+k]==x]
C={p:{v}if v in S else set(S)for p,v in Z.items()};ch=1
while ch:
 ch=0
 for p,s in C.items():
  for t in[*s]:
   for d,k in K.items():
    if not any((-k in[K[x]for x in S.get(u,'')])==(d in S[t])for u in C.get(p+k,'x')):s.discard(t);ch=1;break
E={2*p+k:None if p+k in Z else 0 for p in Z for k in K.values()}|{2*p+K[d]:int(d in S[v])for p,v in Z.items()if v in S for d in K}
def f(E):
 E=dict(E);ch=1
 while ch:
  ch=0
  for p in Z:
   o,u=len(n(p,E,1)),n(p,E,None)
   if o>2 or o+len(u)<2:return
   if u and o in(2,2-len(u)):ch=1;E.update({2*p+k:int(o<2)for k in u})
  seen=set()
  for p in sorted(Z,key=lambda p:len(n(p,E,1))):
   if p in seen or not n(p,E,1):continue
   a,q,L=p,None,1;seen.add(p)
   while 1:
    w=[a+k for k in n(a,E,1)if a+k!=q]
    if not w or w[0]==p:break
    q,a=a,w[0];seen.add(a);L+=1
   if L<len(Z):
    if w:return
    if E.get(p+a)is None and abs(p-a)==1:E[p+a]=0;ch=1
 u=[e for e,v in E.items()if v is None]
 return(E if not u else f({**E,u[0]:1})or f({**E,u[0]:0}))
E=f(E);T={frozenset(v):k for k,v in S.items()}
s=lambda p,t:V[t]*(1+int(p.imag)+1000*int(p.real))
print(sum(s(p,min(c))for p,c in C.items()if len(c)==1),sum(s(p,T[frozenset(d for d in K if E[2*p+K[d]])])for p in Z))
