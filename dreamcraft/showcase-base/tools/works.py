"""works.py: what happened in the base between two saves (chk/a* right after the build, chk/b* later): energy, items, progress of every machine.
Prints local coordinates only."""
import re, sys, collections, glob, json
from multiprocessing import Pool
import volread, exp
O=json.load(open(exp.BASE+'/private.json')); ox,oz=O['ox'],O['oz']
def one(p): return volread.read(p)[3]
def load(k):
    E={}
    with Pool(int(__import__('os').environ.get('BASE_PROCS',3))) as P:
        for q in P.map(one,sorted(glob.glob(exp.BASE+f'/chk/{k}??.gz'))): E.update(q)
    return {(a-ox,b,c-oz):t for (a,b,c),t in E.items()}
def ident(t):
    m=re.search(r'[{,]id:"([a-z0-9_]+:[a-z0-9_/]+)"',t[::-1][:0]+t); 
    ids=re.findall(r'(?:^\{|,)id:"([^"]+)"',top(t)); return ids[-1] if ids else '?'
def top(t):
    """only the outermost level of an SNBT compound"""
    d=0; o=[]; q=False
    for ch in t:
        if ch=='"': q=not q
        if not q and ch in '{[': d+=1
        if d<=1 or q and d<=1: o.append(ch)
        if not q and ch in '}]': d-=1
    return ''.join(o)
def energy(t):
    m=re.search(r'PowerAcceptor:\{[^}]*?energy:(\d+)L?',t) or re.search(r'(?:^\{|,)[eE]nergy:(\d+)L?',top(t)) or re.search(r'EnergyStored:(\d+)',t); return int(m[1]) if m else None
def items(t): return sum(int(q) for q in re.findall(r'[{,][cC]ount:(\d+)',t))
def main():
    A=load('a'); B=load('b'); print(len(A),'block entities ->',len(B),'gone',[(k,ident(A[k])) for k in A if k not in B][:12])
    G=collections.defaultdict(list)
    for k,t in B.items(): G[ident(t)].append(k)
    for i,L in sorted(G.items(),key=lambda a:a[0]):
        e0=[energy(A[k]) if k in A else None for k in L]; e1=[energy(B[k]) for k in L]; d=[(b-a) for a,b in zip(e0,e1) if a is not None and b is not None]; it=[items(B[k])-items(A.get(k,'')) for k in L]; ch=sum(A.get(k)!=B[k] for k in L)
        s=f'{i:52s} n {len(L):4d} changed {ch:4d}'
        if any(q is not None for q in e1): z=[k for k,q in zip(L,e1) if not q]; s+=f' | energy sum {sum(q or 0 for q in e1)} change {sum(d)} empty {len(z)} {z[:4]}'
        if any(it): s+=f' | items {sum(it):+d} in {sum(1 for q in it if q)}'
        print(s)
if __name__=='__main__': main()
