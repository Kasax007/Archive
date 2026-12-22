"""mach.py REGEX [a|b|c]…: energy and slots of machines in the saves; local coordinates"""
import re,sys,works
R=re.compile(sys.argv[1]); S=sys.argv[2:] or ['a','b']
L={k:works.load(k) for k in S}
def slots(t):
    o=[]
    for m in re.finditer(r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}',t):
        q=m[0]; a=re.search(r'Slot:(\d+)b?',q); i=re.search(r'[{,]id:"([^"]+)"',q); c=re.search(r'[{,][cC]ount:(\d+)',q)
        if a and i: o.append(f"{a[1]}:{i[1].split(':')[1]}x{c[1] if c else 1}")
    return ' '.join(o)
for p in sorted(L[S[0]]):
    i=works.ident(L[S[0]][p])
    if not R.search(i): continue
    for s in S:
        t=L[s].get(p,''); pr=re.search(r'currentTickTime:([\d.]+)',t); print(p if s==S[0] else ' '*len(str(p)),s,i.split(':')[1],'E',works.energy(t),'progress',pr[1] if pr else '-','|',slots(t)[:200])
