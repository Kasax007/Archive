"""nightadd.py PLAN name,name,…: adds a tour by night to a client plan (PRIVATE coordinates stay in out/)"""
import json, math, sys
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(BASE+'private.json')); OX,OZ=P['ox'],P['oz']; f=BASE+'out/%s.plan.json'%sys.argv[1]; Q=json.load(open(f)); N=sys.argv[2].split(',')
V={q[0]:q[1:] for q in json.load(open(BASE+'views.json'))}; X=dict(airship=[[-20,226,-108],[-30,218,-148],12],airship_top=[[22,240,-175],[-30,222,-150],12],balloons=[[-150,226,-60],[-200,214,-85],12])
def look(c,t):
    dx,dy,dz=(t[i]-c[i] for i in range(3)); return round(math.degrees(math.atan2(-dx,dz)),1),round(-math.degrees(math.atan2(dy,math.hypot(dx,dz))),1)
L=[{'hud':False},{'c':'gamemode spectator @p','t':5},{'c':'time set 18000','t':5}]; last=None
for n in N:
    c,t,rd=V.get(n) or X[n]; c=[q+.5 for q in c]; t=[q+.5 for q in t]
    if rd!=last: L.append({'rd':rd,'t':5}); last=rd
    L+=[{'tp':[round(c[0]+OX,2),round(c[1]-1.62,2),round(c[2]+OZ,2),*look(c,t)],'t':12},{'w':20},{'drawn':1},{'w':6},{'shot':'night_'+n}]
L+=[{'hud':True},{'c':'time set 5000','t':5}]
Q['tests']=[t for t in Q['tests'] if t['mod']!='nighttour']; M=[t['mod'] for t in Q['tests']]; k=M.index('tour')+1 if 'tour' in M else len(M); Q['tests'].insert(k,{'mod':'nighttour','steps':L}); json.dump(Q,open(f,'w')); print('night pictures',len(N),'tests',[t['mod'] for t in Q['tests']])
