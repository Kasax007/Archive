"""d_signs.py : last pass over the floating captions: one that hangs inside a block comes out to the front of it"""
import math, re
from kit import *
import kit
def shut(x,y,z):
    """does the cell at a point hide a caption? (whole cells, only slabs are measured)"""
    i=get(math.floor(x),math.floor(y),math.floor(z))
    if not i: return False
    s=kit.S[i]; n=s.split('[')[0]; q=B.get(n) or B.get('minecraft:'+n) or {}
    if n.split(':')[-1] in('air','cave_air','light','void_air') or not q.get('col'): return False
    if 'type=bottom' in s: return y-math.floor(y)<.5
    if 'type=top' in s: return y-math.floor(y)>.5
    return True
def size(e):
    yaw=math.radians(float(re.search(r'Rotation:\[(-?[\d.]+)f',e[4])[1])); s=float(re.search(r'scale:\[([\d.]+)f',e[4])[1]); t=re.search(r'text:"((?:[^"\\]|\\.)*)"',e[4])[1].split('\\n')
    return (-round(math.sin(yaw)),round(math.cos(yaw))),(round(math.cos(yaw)),round(math.sin(yaw))),min(max(map(len,t))*6,400)*.025*s,.25*s*len(t),t[0]
def share(p,f,r,w,h,q):
    U=[(-.45+.9*k/(max(3,int(w)+2)-1))*w for k in range(max(3,int(w)+2))]; P=[(u,v) for u in U for v in(.25*h,.75*h)]
    return sum(shut(p[0]+r[0]*u+f[0]*q,p[1]+v,p[2]+r[1]*u+f[1]*q) for u,v in P)/len(P)
def build():
    moved,stuck=[],[]
    for i,e in enumerate(ENT):
        if e[0]!='minecraft:text_display': continue
        f,r,w,h,t=size(e); p=list(e[1:4]); a=0 if f[0] else 2; d=f[0] or f[1]
        for step in range(5):
            if share(p,f,r,w,h,.03)<=.3: break
            p[a]=math.floor(p[a])+1.06 if d>0 else math.floor(p[a])-.06
        else: stuck.append((t[:40],[round(q,2) for q in e[1:4]])); continue
        if p!=list(e[1:4]): moved.append((t[:30],round(p[a]-e[1+a],2),[round(q,1) for q in p])); ENT[i]=(e[0],*p,e[4])
        if share(p,f,r,w,h,.6)>=.5: stuck.append((t[:40],[round(q,2) for q in p],'something right in front'))
    print('captions brought to the front',len(moved),moved,flush=True); print('captions still hidden',stuck,flush=True)
