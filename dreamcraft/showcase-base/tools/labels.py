"""labels.py: every text display of the design, by district (local coordinates); the text only"""
import pickle, re, os, collections
BASE=os.path.dirname(os.path.abspath(__file__)); D=eval(re.search(r'^D=(\[.*?\])\nf=',open(BASE+'/where.py').read(),re.S|re.M)[1])
E=pickle.load(open(BASE+'/full17.pkl','rb'))['ENT']; G=collections.defaultdict(list)
for t,x,y,z,n in ((e+('',))[:5] for e in E):
    if 'text_display' not in t: continue
    s=n[n.index('text:')+5:]; w=''.join(re.findall(r'text:"((?:[^"\\]|\\.)*)"','text:'+s if s.startswith('"') else s)) or s[:90]
    d=next((q[0] for q in D if q[1]<=x<=q[2] and q[3]<=y<=q[4] and q[5]<=z<=q[6]),'-'); G[d].append((round(y),w.replace('\\n',' / ')))
for d,l in G.items():
    seen=collections.OrderedDict()
    for y,w in sorted(l): seen.setdefault(w,y)
    print('##',d,len(l),'|',' · '.join(f'{w}' for w,y in seen.items()))
