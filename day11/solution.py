import re
a=2026
for l in open(0):
 x,m,c,y=re.match(r'acc = (?:acc \+ )?(-?\d+)( - acc)?(?: if acc (.) (-?\d+))?',l).groups()
 if not c or eval(f'a{c}{y}'):a=int(x)-a if m else a+int(x)
print(a)
