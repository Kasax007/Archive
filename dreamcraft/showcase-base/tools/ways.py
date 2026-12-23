"""ways.py: signs of the design with direction and distance from the arrival of their district (local coordinates; no world position)"""
import pickle, re, os, collections, math
BASE=os.path.dirname(os.path.abspath(__file__)); D=eval(re.search(r'^D=(\[.*?\])\nf=',open(BASE+'/where.py').read(),re.S|re.M)[1])
A={'Coral Cove':(-127,66,-167),'Sakura Garden':(-211,169,-15),'Crooked Tower':(-48,187,72),'Wild Island':(-185,194,178),'Hollow Hill':(-50,173,179),'Harvest Isle':(56,146,128),'Great Works':(62,134,46),'The Deep':(47,118,7),'The Vault':(60,142,-8),'Winter Market':(69,176,-149),'End Spire':(187,200,-131),'Ember Forge':(189,142,19),'Tech Isle':(151,150,146),'Zitadelle':(60,165,12),'Marktdorf':(-98,172,-160),'Court of Worlds':(60,159,29),'Villa':(-140,172,-33),'Beacon Hill':(133,160,-46),'Luftschiff':(-2,200,-149)}
W=['Süden','Südwesten','Westen','Nordwesten','Norden','Nordosten','Osten','Südosten']
E=pickle.load(open(BASE+'/full17.pkl','rb'))['ENT']; G=collections.defaultdict(dict)
for t,x,y,z,n in ((e+('',))[:5] for e in E):
    if 'text_display' not in t: continue
    s=n[n.index('text:')+5:]; w=''.join(re.findall(r'text:"((?:[^"\\]|\\.)*)"','text:'+s if s.startswith('"') else s)) or s[:40]
    d=next((q[0] for q in D if q[1]<=x<=q[2] and q[3]<=y<=q[4] and q[5]<=z<=q[6]),'-')
    if d in A:
        ax,ay,az=A[d]; dx,dz=x-ax,z-az; r=math.hypot(dx,dz); a=math.degrees(math.atan2(-dx,dz))%360
        G[d].setdefault(w,f'{round(r)} {W[round(a/45)%8] if r>4 else "hier"} h{round(y-ay):+d}')
for d in G: print('##',d,' | '.join(f'{w[:44]}: {p}' for w,p in G[d].items() if w.upper()==w or len(G[d])<30))
