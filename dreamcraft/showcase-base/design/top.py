"""top.py OUT x0,z0,x1,z1 [ymax] [grid]: map picture from above of the saved base with a coordinate grid (preview only, local coordinates)"""
import sys, json, numpy as np, kit
from kit import *
from PIL import Image, ImageDraw
def load(f='../full.npz'):
    d=np.load(f,allow_pickle=True); return d['v'],[str(q) for q in d['s']]
def top(v,s,x0,z0,x1,z1,ymax=319,grid=20,k=4,out='top.png',hide=()):
    col=np.zeros((len(s),3),float); air=np.zeros(len(s),bool)
    for i,q in enumerate(s):
        b=B.get(q.split('[')[0]); air[i]=q.split('[')[0] in('air','minecraft:air','cave_air') or i==0 or not b or any(h in q for h in hide)
        c=(b or {}).get('col') or 0x787878; col[i]=((c>>16)&255,(c>>8)&255,c&255)
    a=v[:ymax-Y0+1,z0+HZ:z1+HZ+1,x0+HX:x1+HX+1]; m=~air[a]; n=a.shape[0]; h=n-1-np.argmax(m[::-1],0); h=np.where(m.any(0),h,0); t=np.take_along_axis(a,h[None],0)[0]; p=col[t]
    hh=h.astype(float); sh=1+np.clip((hh-np.roll(hh,1,1))*.06+(hh-np.roll(hh,1,0))*.06,-.35,.3); p=np.clip(p*sh[...,None]*(.75+.25*np.clip((hh+Y0-100)/100,0,1))[...,None],0,255); p[~m.any(0)]=(20,30,60)
    im=Image.fromarray(p.astype(np.uint8)).resize(((x1-x0+1)*k,(z1-z0+1)*k),Image.NEAREST); d=ImageDraw.Draw(im)
    for x in range((x0//grid+1)*grid,x1+1,grid): d.line([((x-x0)*k,0),((x-x0)*k,im.height)],fill=(255,255,255) if x%100==0 else (90,90,110)); d.text(((x-x0)*k+2,2),str(x),fill=(255,255,0))
    for z in range((z0//grid+1)*grid,z1+1,grid): d.line([(0,(z-z0)*k),(im.width,(z-z0)*k)],fill=(255,255,255) if z%100==0 else (90,90,110)); d.text((2,(z-z0)*k+2),str(z),fill=(255,255,0))
    im.save(out); return h+Y0
if __name__=='__main__':
    a=sys.argv; x0,z0,x1,z1=[int(q) for q in a[2].split(',')]; v,s=load(a[6] if len(a)>6 else '../full.npz'); top(v,s,x0,z0,x1,z1,int(a[3]) if len(a)>3 else 319,int(a[4]) if len(a)>4 else 20,int(a[5]) if len(a)>5 else max(1,1500//(x1-x0)),a[1])
