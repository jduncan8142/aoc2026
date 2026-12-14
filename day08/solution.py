import re
from math import isqrt
s,a,n=re.findall(r': (\w+)',open(0).read());a,n,L=int(a),int(n),len(s)
def c(i):
 while i>=L:N=(isqrt(8*(i-L)+1)+1)//2;i=2*N-2-(i-L-N*(N-1)//2)
 return s[i]
for o in(0,10**14):print(''.join(c(i+o-1)for i in range(a,a+n)))
