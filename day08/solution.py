import re
s,a,n=re.findall(r': (\w+)',open(0).read());s=list(s);a,n=int(a),int(n)
N=0
while len(s)<a+n:N+=1;s+=s[N-1:2*N-1][::-1]
print(''.join(s[a-1:a+n-1]))
