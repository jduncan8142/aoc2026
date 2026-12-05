from collections import Counter
s=open(0).read().strip();C=Counter(s);d=lambda p,t:(t-p-1)%6+1;a=b=p=q=0
for c in s:t='roygbv'.find(c);a+=d(p,t);p=t
for _ in s:t=max((d(q,t),t)for t in range(6)if C['roygbv'[t]])[1];C['roygbv'[t]]-=1;b+=d(q,t);q=t
print(a,b)
