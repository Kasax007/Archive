"""texts.py : text displays and item displays that sit inside a block or right behind one (local coordinates)"""
import json, math, pickle, re, sys
import numpy as np
B0='/tmp/claude-0/s/227496826151/scratchpad/base/'
d=np.load(B0+(sys.argv[1] if len(sys.argv)>1 else 'full.npz'),allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]; E=pickle.load(open(B0+'full.pkl','rb'))['ENT']
AIR=('air','cave_air','light','void_air','short_grass','water')
def at(x,y,z):
    x,y,z=math.floor(x)+272,math.floor(y)-32,math.floor(z)+248
    return S[V[y,z,x]] if 0<=x<544 and 0<=y<288 and 0<=z<496 else ''
n=0; bad=[]
for e in E:
    if e[0] not in('minecraft:text_display','minecraft:item_display'): continue
    n+=1; x,y,z=e[1:4]; sc=float(re.search(r'scale:\[([\d.]+)f',e[4])[1])
    if e[0].endswith('text_display'):
        yaw=float(re.search(r'Rotation:\[(-?[\d.]+)f',e[4])[1]); t=re.search(r'text:"((?:[^"\\]|\\.)*)"',e[4])[1]; lines=max(1,t.count('\\n')+1); f=(-math.sin(math.radians(yaw)),math.cos(math.radians(yaw))); r=(math.cos(math.radians(yaw)),math.sin(math.radians(yaw)))
        w=min(len(max(re.split(r'\\n',t),key=len))*6,400)*.025*sc; h=.25*sc*lines; hid=[]
        for u in np.linspace(-w/2*.9,w/2*.9,max(3,int(w)+2)):
            for v in(.25*h,.75*h):
                for q in(.03,.5):
                    b=at(x+r[0]*u+f[0]*q,y+v,z+r[1]*u+f[1]*q); b=b.split('[')[0].split(':')[-1]
                    if b and b not in AIR: hid.append((q,b))
        near=[b for q,b in hid if q<.1]; tot=max(3,int(w)+2)*2
        if len(near)>=tot*.3 or len([1 for q,b in hid if q>.1])>=tot*.5: bad.append((round(x,2),round(y,2),round(z,2),int(yaw),t[:40],f'{len(near)}/{tot} inside',sorted(set(b for q,b in hid))[:4]))
    else:
        b=at(x,y,z).split('[')[0].split(':')[-1]
        if b and b not in AIR: bad.append((round(x,2),round(y,2),round(z,2),'item',re.search(r'id:"([^"]*)"',e[4])[1],b))
print(n,'displays,',len(bad),'hidden or partly hidden')
for q in bad: print(q)
