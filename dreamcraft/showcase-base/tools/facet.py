"""facet.py OUT id...: every block in its four directions (S E N W), large"""
import sys,sheet,models as m
B=m.load_blocks(); ids=[]
for b in sys.argv[2:]:
    b0=b.split('[')[0]; d=dict(q.split('=') for q in m.BLK[b0]['d'].split(',') if q)
    if '[' in b: d.update(q.split('=') for q in b[:-1].split('[')[1].split(','))
    for f in('south','east','north','west'):
        e=dict(d); 
        if 'facing' in m.BLK[b0]['p']: e['facing']=f
        ids.append(b0+'['+','.join(f'{k}={v}' for k,v in e.items())+']')
sheet.sheet(sys.argv[1],ids,cols=12,scale=56)
