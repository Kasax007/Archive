import json,glob,time,numpy as np, pickle
from kit import *
import kit
def load(cache=BASE+'/terrain/'+(__import__('os').environ.get('BASE_TERRAIN') or 'all')+'.npz'):
    if os.path.exists(cache):
        d=np.load(cache,allow_pickle=True); names=[str(x) for x in d['s']]; m=np.array([sid(q) for q in names],np.uint16); kit.V[:]=m[d['v']]; kit.BE.update(json.loads(str(d['be']))and{tuple(map(int,k.split())):v for k,v in json.loads(str(d['be'])).items()}); return
    P=json.load(open(BASE+'/private.json'))
    for f in sorted(glob.glob(BASE+'/terrain/t*.gz')): load_tile(f,P['ox'],P['oz'])
    np.savez_compressed(cache,v=kit.V,s=np.array(kit.S),be=json.dumps({' '.join(map(str,k)):v for k,v in kit.BE.items()}))
if __name__=='__main__':
    t=time.time(); load(); print('load',round(time.time()-t,1),'s',len(kit.S),'states',len(kit.BE),'block entities', kit.UNKNOWN)
    solid=(V>0)
    # height profile: how much of the plot is filled per level
    for y in range(Y0,Y1+1,12): print(y, round(float(solid[y-Y0].mean()),3), end=' | ')
    print()
    u,c=np.unique(V,return_counts=True); o=np.argsort(-c)[:40]; print([(S[u[i]].split('[')[0].replace('minecraft:',''),int(c[i])) for i in o])
    top=np.where(solid.any(0), SY-1-np.argmax(solid[::-1],axis=0),0)+Y0; print('top min/max/mean',top.min(),top.max(),top.mean())
    from PIL import Image
    import matplotlib; 
