"""be1.gen.py : asks the test server whether everything that was written into containers, frames and machines really is in there  (writes proto/be1.txt, PRIVATE; evaluation: be1eval.py)"""
import json, re, pickle
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(b+'private.json')); ox,oz=P['ox'],P['oz']
BE={k:v for k,v in pickle.load(open(b+'live.pkl','rb'))['BE'].items() if isinstance(v,str)}
for m in('d_bounce','d_life','d_home'):
    for x,y,z,q,nb,old in json.load(open(b+f'out/{m}.diff.json'))['blocks']:
        if nb: BE[(x,y,z)]=nb
Q={k:v for k,v in BE.items() if re.search(r'id:"[a-z_]+:[a-z_0-9/]+"',v) and not (-92<k[0]<-67 and -52<k[2]<-29)}
ch=sorted({((x+ox)>>4,(z+oz)>>4) for x,y,z in Q}); L=['gamerule max_command_forks 100000']+[f'forceload add {a*16} {c*16}' for a,c in ch]+['@wait 15']
for i,(x,y,z) in enumerate(Q):
    L+=[f'say BE {x},{y},{z}',f'data get block {x+ox} {y} {z+oz}']+(['@wait 0.05'] if i%4==3 else [])
L+=['say ALL ASKED','@until 60 ALL ASKED','@wait 2']; open(b+'proto/be1.txt','w').write('\n'.join(L)+'\n'); json.dump({f'{x},{y},{z}':v for (x,y,z),v in Q.items()},open(b+'out/be1.want.json','w')); print(len(Q),'blocks',len(ch),'chunks')
