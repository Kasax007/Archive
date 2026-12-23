"""ctxlabel.py : nearest captions and residents of every empty container -> out/ctx.label.json (design coordinates, no private data)"""
import pickle, re, json, collections
b='/tmp/claude-0/s/227496826151/scratchpad/base/'
E=[tuple(e)+('',) for e in pickle.load(open(b+'live.pkl','rb'))['ENT']]
for m in('d_bounce','d_life','d_home'): E+=[tuple(e) for e in json.load(open(f'{b}out/{m}.diff.json'))['ents']]
T=[];V=[]
def txt(n):
    if 'text:' not in n: return ''
    s=n[n.index('text:')+5:]; w=''.join(re.findall(r'text:"((?:[^"\\]|\\.)*)"','text:'+s if s.startswith('"') else s)) or s[:60]
    return w.replace('\\n',' / ')
for e in E:
    t,x,y,z,n=(tuple(e)+('',))[:5]
    if 'text_display' in t:
        w=txt(n)
        if w and '█' not in w: T.append((x,y,z,w[:60]))
    elif 'villager' in t:
        p=re.search(r'profession:"([^"]+)"',n); V.append((x,y,z,p[1] if p else t))
K=json.load(open(b+'out/ct1.kinds.json')); out={}
for k,L in K.items():
    for x,y,z in L:
        a=sorted(((x-q[0])**2+(z-q[2])**2+4*(y-q[1])**2,q[3]) for q in T); c=sorted(((x-q[0])**2+(z-q[2])**2+4*(y-q[1])**2,q[3]) for q in V)
        out[f'{x},{y},{z}']=[[round(d**.5,1),w] for d,w in a[:3] if d<200]+[[round(d**.5,1),'V:'+w] for d,w in c[:1] if d<64]
json.dump(out,open(b+'out/ctx.label.json','w')); print(len(T),len(V),len(out))
