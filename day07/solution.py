import sys;from functools import cache;sys.setrecursionlimit(10**5)
R={l.split()[0]:l.split()[2:]for l in open(0)if l.strip()}
v=lambda s:complex(*map(int,s.split(',')))
@cache
def p(k):a,b,*c=R[k];return v(b)if a=='at'else v(a)+p(c[0])if b=='from'else(p(b)+p(c[1]))/2
z=p('SHOVEL');print(f'{z.real:.15g},{z.imag:.15g}')
