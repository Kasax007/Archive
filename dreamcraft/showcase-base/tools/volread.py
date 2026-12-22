"""read a dcbase volume: (x0,y0,z0,sx,sy,sz), states, index array [y,z,x], {(x,y,z): SNBT}"""
import gzip,struct,sys
import numpy as np
def read(p):
    d=gzip.open(p).read(); h=struct.unpack_from('>7i',d,0); n=h[6]; o=28; S=[]
    for _ in range(n): l=struct.unpack_from('>H',d,o)[0]; S.append(d[o+2:o+2+l].decode()); o+=2+l
    m=h[3]*h[4]*h[5]; V=np.frombuffer(d,'>i4',m,o).reshape(h[4],h[5],h[3]); o+=4*m
    k=struct.unpack_from('>i',d,o)[0]; o+=4; BE={}
    for _ in range(k):
        l=struct.unpack_from('>i',d,o)[0]; t=d[o+4:o+4+l].decode(); o+=4+l; a=t.split(' ',3); BE[tuple(map(int,a[:3]))]=a[3]
    return h[:6],S,V,BE
