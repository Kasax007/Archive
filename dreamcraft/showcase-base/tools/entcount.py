"""entcount.py: living things of the base per isle (local coordinates only)"""
import pickle, collections, math, sys
o=pickle.load(open('live.pkl','rb')); print(type(o), (list(o)[:6] if isinstance(o,dict) else [type(x) for x in o][:6]))
E=o['ent'] if isinstance(o,dict) and 'ent' in o else o.get('ENT') if isinstance(o,dict) else o[1]
P={'Citadel':(60,-10),'End':(212,-150),'Harvest':(40,178),'Tower':(-48,88),'Ember':(222,10),'Sakura':(-222,-20),'Tech':(186,165),'Villa':(-140,-50),'Village':(-98,-196),'Winter':(75,-185),'Hollow':(-74,192),'Cove':(-165,-165),'Wild':(-165,60),'Beacon':(133,-46),'Airship':(-30,-149),'Home':(-80,-10)}
c=collections.defaultdict(collections.Counter)
for t,x,y,z,nb in E:
    if t.split(':')[1] in('text_display','item_display','block_display','item_frame','glow_item_frame','armor_stand','interaction','painting','marker'): continue
    k=min(P,key=lambda k:math.hypot(P[k][0]-x,P[k][1]-z)); c[k][t.split(':')[1]]+=1
for k in P: print(k,sum(c[k].values()),dict(c[k]))
print(collections.Counter(t.split(':')[1] for t,*_ in E).most_common(40))
