"""compare the saved areas of the test world (chk/a*.gz) with the design; prints local coordinates only"""
import json,sys,time,collections,re,glob,pickle
import numpy as np
import exp, volread
from multiprocessing import Pool
O=json.load(open(exp.BASE+'/private.json')); ox,oz=O['ox'],O['oz']
def world(pat='chk/a??.gz'):
    s2={}; W=None
    for p in sorted(glob.glob(exp.BASE+'/'+pat)):
        h,S,V,BE=volread.read(p); m=np.array([s2.setdefault(q,len(s2)) for q in S],np.int32); A=m[V]
        if W is None: W=np.full((288,496,544),-1,np.int32); E={}
        x,y,z=h[0]-ox,h[1],h[2]-oz; W[y-32:y-32+h[4],z+248:z+248+h[5],x+272:x+272+h[3]]=A
        for (a,b,c),q in BE.items(): E[(a-ox,b,c-oz)]=q
    return W,list(s2),E
if __name__=='__main__':
    t=time.time(); v,s,b,p,tb,_,_=exp.load(); B=exp.blocks(); T,rock=exp.targets(v,s,b,B,p['BE'],tb); W,ws,E=world(); print('loaded',round(time.time()-t,1))
    m={q:i for i,q in enumerate(s)}; w2=np.array([m.get(q,-9) for q in ws]+[-7],np.int32)[W]
    vis=T>=0; bad=vis&(w2!=v); print('visible cells',int(vis.sum()),'differ',int(bad.sum()))
    hid=(T<=-2); rk=np.array(list(rock)+[False]*10); hb=hid&~np.array([bool(exp.ROCK.match(q)) for q in ws]+[False])[W]; print('hidden cells that are not rock',int(hb.sum()))
    leave=(T==-1)&(w2!=v); print('untouched cells that differ',int(leave.sum()))
    c=collections.Counter()
    y,z,x=np.nonzero(bad); 
    for q in zip(v[bad].tolist(),W[bad].tolist()): c[(s[q[0]],ws[q[1]] if q[1]>=0 else 'none')]+=1
    ex={}
    for i,(a,q) in enumerate(zip(v[bad].tolist(),W[bad].tolist())): ex.setdefault((s[a],ws[q] if q>=0 else 'none'),(int(x[i])-272,int(y[i])+32,int(z[i])-248))
    for (a,q),n in c.most_common(70): print(n,a,'->',q,ex[(a,q)])
    y,z,x=np.nonzero(leave); c=collections.Counter(); ex={}
    for i,(a,q) in enumerate(zip(v[leave].tolist(),W[leave].tolist())): k=(s[a],ws[q] if q>=0 else 'none'); c[k]+=1; ex.setdefault(k,(int(x[i])-272,int(y[i])+32,int(z[i])-248))
    print('--- untouched'); 
    for (a,q),n in c.most_common(25): print(n,a,'->',q,ex[(a,q)])
    be=set(p['BE']); print('BE design',len(be),'missing in world',len([k for k in be if k not in E]),[ (k,s[v[k[1]-32,k[2]+248,k[0]+272]]) for k in be if k not in E][:10])
