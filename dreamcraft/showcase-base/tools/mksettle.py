"""mksettle.py: turns the game's own answer (chk/shape.txt: which state every block would take after a neighbour update) into a table in local
coordinates (design/settle.json) that the design applies at the end, so nothing jumps when a neighbour changes.  Entries of several test builds add up."""
import json,re
O=json.load(open('private.json')); P='design/settle.json'
try: T={tuple(q[:3]):q[3:] for q in json.load(open(P))}
except FileNotFoundError: T={}
n=0
for l in open('chk/shape.txt'):
    a,b=l.rstrip('\n').split(' -> '); x,y,z,o=a.split(' ',3); i,j=o.split('[')[0],b.split('[')[0]
    if i!=j or re.search('street_lamp|cable_connector|_vines',i): continue
    T[(int(x)-O['ox'],int(y),int(z)-O['oz'])]=[o,b]; n+=1
T={k:v for k,v in T.items() if not re.search('cable_connector|_vines',v[0])}   # rules of their own in d_settle.py
json.dump([list(k)+v for k,v in sorted(T.items())],open(P,'w')); print(n,'states taken,',len(T),'in the table')
