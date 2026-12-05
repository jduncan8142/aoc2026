import sys,os,re,urllib.request
from markdownify import markdownify as md
y,d,out=2026,int(sys.argv[1]),sys.argv[2]
h={'User-Agent':'github.com/jduncan8142/aoc2026'}
if os.environ.get('AOC_SESSION'): h['Cookie']='session='+os.environ['AOC_SESSION']
r=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=h)).read().decode()
p=r(f'https://adventofcode.com/{y}/day/{d}')
arts=re.findall(r'<article class="day-desc">(.*?)</article>',p,re.S)
os.makedirs(out,exist_ok=True)
open(f'{out}/puzzle.md','w').write(f'# https://adventofcode.com/{y}/day/{d}\n\n'+'\n\n'.join(md(a,heading_style='ATX').strip() for a in arts)+'\n')
if 'AOC_SESSION' in os.environ: open(f'{out}/input.txt','w').write(r(f'https://adventofcode.com/{y}/day/{d}/input'))
print(d,len(arts))
