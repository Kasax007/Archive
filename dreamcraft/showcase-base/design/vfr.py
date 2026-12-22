"""vfr.py NPZ OUT x,y,z,f 'u,v,w;u,v,w;fov[;night]' ...: like vin.py, cameras given in the frame of a house"""
import sys, subprocess
from house import Fr
X=sys.argv[3].split(','); F=Fr(int(X[0]),int(X[1]),int(X[2]),X[3]); L=[]
for q in sys.argv[4:]:
    p=q.split(';'); a,b=[F.p(*[float(k) for k in t.split(',')]) for t in p[:2]]; L.append(';'.join([','.join(str(k+.5*(i!=1)) for i,k in enumerate(a)),','.join(str(k+.5*(i!=1)) for i,k in enumerate(b))]+p[2:]))
sys.exit(subprocess.call([sys.executable,'vin.py',sys.argv[1],sys.argv[2],*L]))
