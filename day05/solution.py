import re
def f(v,b):
 if b=='oct':return int(oct(v)[2:])
 if b=='bksp':return v//10
 if b[0]in'*/':n=int(b[1:]);return v*n if b[0]=='*'else v//n
 if'->'in b:a,c=b.split('->');return int(str(v).replace(a,c))
 return int(f'{v}{b}')
B=re.findall(r'\[(.*?)\]',open(0).read());S={0}
for _ in'abc':S|={f(v,b)for v in S for b in B}
print(sum(S))
