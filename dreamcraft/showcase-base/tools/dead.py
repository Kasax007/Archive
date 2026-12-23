"""dead.py FILE.py : removes `X if 0 else Y` leftovers (keeps Y) and statements `... if 0 else None`; the meaning stays the same"""
import ast, sys
p=sys.argv[1]; s=open(p).read()
def once(s):
    t=ast.parse(s); L=s.split('\n'); off=[0]
    for q in L: off.append(off[-1]+len(q.encode())+1)
    b=s.encode(); pos=lambda l,c:off[l-1]+c
    for n in ast.walk(t):
        for f in('body','orelse','finalbody'):
            for q in getattr(n,f,[]) if isinstance(getattr(n,f,None),list) else []:
                if isinstance(q,ast.Expr) and isinstance(q.value,ast.IfExp) and isinstance(q.value.test,ast.Constant) and q.value.test.value==0 and isinstance(q.value.orelse,ast.Constant) and q.value.orelse.value is None:
                    a,e=pos(q.lineno,q.col_offset),pos(q.end_lineno,q.end_col_offset); return (b[:a]+b'pass'+b[e:]).decode()
    for n in ast.walk(t):
        if isinstance(n,ast.IfExp) and isinstance(n.test,ast.Constant) and n.test.value==0:
            a,e=pos(n.lineno,n.col_offset),pos(n.end_lineno,n.end_col_offset); y=ast.get_source_segment(s,n.orelse); return (b[:a]+y.encode()+b[e:]).decode()
    return None
k=0
while True:
    n=once(s)
    if n is None: break
    s=n; k+=1
import re
s=re.sub(r'; pass(?=;|$)','',s,flags=re.M); s=re.sub(r'(?m)^(\s*)pass; ',r'\1',s)
ast.parse(s); open(p,'w').write(s); print('removed',k,'left',s.count('if 0 else'))
