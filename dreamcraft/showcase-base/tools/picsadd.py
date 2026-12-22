"""picsadd.py PLAN LIST.json: adds pictures of the isles to a client plan; every entry: name, camera, target, view distance, time of day,
optionally 'snow' (weather rain).  PRIVATE: world coordinates stay in out/."""
import json, math, sys
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(BASE+'private.json')); OX,OZ=P['ox'],P['oz']; f=BASE+'out/%s.plan.json'%sys.argv[1]; Q=json.load(open(f))
def look(c,t):
    dx,dy,dz=(t[i]-c[i] for i in range(3)); return round(math.degrees(math.atan2(-dx,dz)),1),round(-math.degrees(math.atan2(dy,math.hypot(dx,dz))),1)
L=[{'hud':False},{'c':'gamemode spectator @p','t':5}]; last=[None]*3
for n,c,t,rd,tm,*w in json.load(open(BASE+sys.argv[2])):
    w=w[0] if w else 'clear'
    if rd!=last[0]: L.append({'rd':rd,'t':5})
    if tm!=last[1]: L.append({'c':'time set %d'%tm,'t':4})
    if w!=last[2]: L+=[{'c':'weather '+('rain' if w=='snow' else 'clear'),'t':4},{'w':130 if w=='snow' or last[2] else 2}]
    last=[rd,tm,w]
    L+=[{'tp':[round(c[0]+OX,2),round(c[1]-1.62,2),round(c[2]+OZ,2),*look(c,t)],'t':12},{'w':30},{'drawn':1},{'w':8},{'shot':n}]
L+=[{'hud':True},{'c':'weather clear','t':4},{'c':'time set 5000','t':5},{'rd':6,'t':5},{'c':'gamemode creative @p','t':4}]
Q['tests']=[t for t in Q['tests'] if t['mod']!='isles']+[{'mod':'isles','steps':L}]; json.dump(Q,open(f,'w')); print('pictures',sum('shot' in q for q in L),'tests',[t['mod'] for t in Q['tests']])
