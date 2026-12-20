"""Held-boundary section feasibility check for A1, C4 and D3; no raster output."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered
from perfil_anclado import collared_profile

Z={
 'A1': ('x', [(1018,299.5),(1020,298.5),(1022,298.5),(1024,298.5),(1026,298),(1028,297.5)],
          (293,307), 2,1.35,1,(301,305),(296,300)),
 'C4': ('y', [(185,1262.5),(187,1262.5),(189,1263),(191,1263.5),(195,1263.5),(199,1263)],
          (1254,1267), 2,1.05,-1,(1258,1261),(1262,1264)),
 'D3': ('y', [(287,1276),(289,1277),(291,1276.5)],
          (1270,1283), 2,1.25,-1,(1271,1274),(1275,1278)),
}
def run(original,retained,trial,out):
    inputs=[lum(registered(original))]
    inputs.extend(lum(np.asarray(Image.open(p).convert("RGB"),float)) for p in (retained,trial))
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['id','station','frame','sigma','state','peak','old_mass','target_mass','reverse_mass','net'])
        for key,(axis,stations,(l,r),c,width,sign,old,target) in Z.items():
            px=np.arange(l-5,r+6)
            mids=px[:-1]+.5
            for z,center in stations:
                before=[np.median(a[px-175,z-877:z-874],axis=1) if axis=='x'
                        else np.median(a[z-176:z-173,px-876],axis=0) for a in inputs]
                state='profile'
                try:
                    before.append(collared_profile(px,before[1],l,r,center,collar=c,width=width,sign=sign))
                except ValueError as e:
                    state=str(e)
                for name,v in zip(('ref','992','1037','section_only'),before):
                    net=sign*(v[r-px[0]]-v[l-px[0]])
                    for sigma in (.8,1.4):
                        s=sign*np.diff(gaussian_filter1d(v,sigma))
                        m=(mids>=l)&(mids<=r)
                        w.writerow([key,z,name,sigma,state,mids[m][np.argmax(s[m])],
                                    *[f'{np.maximum(s[(mids>=a)&(mids<=b)],0).sum():.3f}' for a,b in (old,target)],
                                    f'{np.maximum(-s[m],0).sum():.3f}',f'{net:.3f}'])
if __name__=='__main__':run(*sys.argv[1:])
