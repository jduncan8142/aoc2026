import numpy as np
N={};E=[];B=[];v=lambda s:complex(*map(int,s.split(',')))
for j,l in enumerate(open(0)):
 k,_,a,b,*c=l.split()
 E+=[(j,N.setdefault(n,len(N)),w)for n,w in[(k,1)]+([]if a=='at'else[(c[0],-1)]if b=='from'else[(k,1),(b,-1),(c[1],-1)])]
 B+=[v(b)if a=='at'else v(a)if b=='from'else 0]
M=np.zeros((len(B),len(N)))
for j,i,w in E:M[j,i]+=w
s=np.linalg.lstsq(M,B)[0]
for k in'SHOVEL','X':
 if k in N:z=s[N[k]];print(f'{z.real:.0f},{z.imag:.0f}')
