"""camfr.py: cameras for vin.py inside a frame: name;u,v,w;u,v,w(look);fov"""
import sys
sys.path.insert(0,'.')
from house import Fr
FR={'air':Fr(-30,196,-148,'west'),'ship':Fr(-107,62,-131,'north'),'pag':Fr(-235,172,-23,'east'),'mill':Fr(-6,146,206,'east')}
for q in sys.argv[1:]:
    n,a,b,f=q.split(';'); F=FR[n]; p=F.p(*[float(t) for t in a.split(',')]); l=F.p(*[float(t) for t in b.split(',')]); print('%.2f,%.2f,%.2f;%.2f,%.2f,%.2f;%s'%(p[0]+.5,p[1]+.62,p[2]+.5,l[0]+.5,l[1]+.5,l[2]+.5,f))
