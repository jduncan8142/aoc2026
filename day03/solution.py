L=open(0).read().split();g={complex(c,r)for r,l in enumerate(L)for c,x in enumerate(l)if x=='#'}
print(sum({a+k,a+k*1j,a+k+k*1j}<=g for a in g for k in range(1,len(L))),sum(d.real>0<=d.imag and{a+d*1j,b+d*1j}<=g for a in g for b in g for d in[b-a]))
