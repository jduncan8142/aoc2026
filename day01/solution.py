from collections import Counter;from math import prod
c=Counter(open(0).read().split()).most_common();f=lambda x:prod(int(k)for k,_ in x)
print(f(c[:3]),f(c[-3:]))
