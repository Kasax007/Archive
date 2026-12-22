"""lostbe.py: builds the design and lists every working block (storage, machines, cables) that a later step of the build overwrote.  Local coordinates only."""
import sys,re,os,runpy,collections
D='/tmp/claude-0/s/227496826151/scratchpad/base/design'; sys.path.insert(0,D); os.chdir(D)
import kit
W=re.compile(r'^(toms_storage|storagedrawers|easy_mob_farm|energizedpower|techreborn|rftools\w*|ironfurnaces|trashcans|mcjtylib|quarryplus|chunkloaders|farmingforblockheads|cookingforblockheads):|^(minecraft:)?hopper|^raft:\w*(solar|battery|turbine|cable|compressor)|^(minecraft:)?(chest|barrel|beacon|dispenser|crafter)')
LOG={}; old=kit.put1
def put1(x,y,z,s,be=None):
    old(x,y,z,s,be)
    if isinstance(s,str) and W.match(s):
        f=sys._getframe(1); g=f.f_back; LOG.setdefault((int(x),int(y),int(z)),[]).append((s.split('[')[0],f.f_code.co_filename.split('/')[-1]+':'+str(f.f_lineno),g.f_code.co_filename.split('/')[-1]+':'+str(g.f_lineno) if g else ''))
kit.put1=put1
sys.argv=['main.py']; runpy.run_path(D+'/main.py',run_name='__main__')
R=collections.defaultdict(list)
for q,H in LOG.items():
    i=kit.get(*q); m=kit.name(i) if i else 'air'
    for n,a,b in dict.fromkeys(H):
        n=n if ':' in n else 'minecraft:'+n
        if m!=n: R[(n,m,(a if 'supply' not in a and 'tech.py' not in a else b)+' then '+(H[-1][1] if H[-1][0]!=n else '?'))].append(q)
print('OVERWRITTEN working blocks',sum(map(len,R.values())))
for k,L in sorted(R.items()): print(k[0],'->',k[1],k[2],len(L),L[:3])
