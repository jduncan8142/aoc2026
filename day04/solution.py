f=lambda l:next(p for p in range(1,len(l)+1)if all(len(set(l[i::p])-{'?'})<2 for i in range(p)))
s=open(0).read();print(sum(map(f,s.split())),f(''.join(s.split())))
