L=open(0).read().split();g={(r,c)for r,l in enumerate(L)for c,x in enumerate(l)if x=='#'}
print(sum({(r+k,c),(r,c+k),(r+k,c+k)}<=g for r,c in g for k in range(1,len(L))))
