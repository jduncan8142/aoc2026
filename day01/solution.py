from collections import Counter;from math import prod
print(prod(int(k)for k,_ in Counter(open(0).read().split()).most_common(3)))
