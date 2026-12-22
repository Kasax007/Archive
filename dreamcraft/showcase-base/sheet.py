"""sheet.py OUT.png id [id ...] | -r REGEX [-x EXCLUDE] [-full] [-n MAX] : contact sheet of blocks with their names."""
import sys, json, re, math, subprocess, numpy as np, models as m
from PIL import Image, ImageDraw, ImageFont
def sheet(out, ids, cols=16, scale=40, wall=False):
    B=m.load_blocks(); rows=math.ceil(len(ids)/cols); dx,dz=2.5,4.6; p=math.radians(30)
    W=int(cols*dx*scale)+20; H=int((rows*dz*math.sin(p)+1.6)*scale)
    S=['minecraft:air','minecraft:smooth_quartz']; X=int(cols*dx)+4; Z=int(rows*dz)+6
    v=np.zeros((5,Z,X),np.uint16); pos=[]
    for i,b in enumerate(ids):
        r,c=divmod(i,cols); x=int(1+c*dx); z=int(2+r*dz)
        st=b if '[' in b else b+(('['+B[b]['d']+']') if b in B and B[b].get('d') else '')
        if st not in S: S.append(st)
        k=S.index(st); v[1,z,x]=k
        if wall: v[1,z,x+1]=k; v[2,z,x]=k; v[2,z,x+1]=k
        pos.append((x+.5+(.5 if wall else 0),1.0,z+1.0,b))
    m.write_scene('sheets/_t.bin',v,S,(0,0,0))
    cx=(cols*dx)/2+.8; cz=(rows*dz)/2+1.2; d=60
    o=(cx,1+d*math.sin(p),cz+d*math.cos(p))
    subprocess.run(['nice','-n','15','./render','sheets/_t.bin','sheets/_t.ppm','--cam',*map(str,o),'180','30','--ortho',str(H/scale),'--size',str(W),str(H),'--spp','3','--ao','3','--threads','2','--sun','150','50'],check=True)
    im=Image.open('sheets/_t.ppm').convert('RGB'); g=ImageDraw.Draw(im)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',9)
    for x,y,z,b in pos:
        u=x-o[0]; w=(y-o[1])*math.cos(p)-(z-o[2])*math.sin(p)
        px=W/2+u*scale; py=H/2-w*scale
        t=b.split('[')[0].split(':')[1]; ln=[]; cur=''
        for part in re.split(r'(?<=[_/])',t):
            if g.textlength(cur+part,font=f)>dx*scale-4: ln.append(cur); cur=part
            else: cur+=part
        ln.append(cur)
        for i,l in enumerate(ln[:3]): g.text((px,py+3+i*10),l,font=f,fill=(255,255,255),anchor='mt',stroke_width=1,stroke_fill=(0,0,0))
    im.save(out); print(out,im.size,len(ids))
if __name__=='__main__':
    a=sys.argv[1:]; out=a[0]; a=a[1:]; ids=[]; mx=200; wall='-w' in a; full='-full' in a; ex=None; rx=None
    i=0
    while i<len(a):
        if a[i]=='-r': rx=a[i+1]; i+=2
        elif a[i]=='-x': ex=a[i+1]; i+=2
        elif a[i]=='-n': mx=int(a[i+1]); i+=2
        elif a[i] in('-w','-full'): i+=1
        else: ids.append(a[i]); i+=1
    if rx: ids+=[b for b in m.load_blocks() if re.search(rx,b) and not(ex and re.search(ex,b)) and (not full or m.BLK[b]['full'])]
    sheet(out,ids[:mx],wall=wall)
