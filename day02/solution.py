p=s=0
for c in open(0).read().strip():t='roygbv'.find(c);s+=(t-p-1)%6+1;p=t
print(s)
