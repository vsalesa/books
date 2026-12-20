"""Measure multi-station continuity; an isolated peak does not qualify."""
import csv
import sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered
from diagnostico_corredores_pos1033 import track_profiles

ZONES={
 "A1":("x",range(1018,1029),293,307,1),
 "B4":("x",range(1207,1218),348,356,-1),
 "C3_rise":("y",range(211,218),1243,1250,1),
 "C3_fall":("y",range(211,218),1248,1254,-1),
 "D3":("y",range(287,292),1271,1281,-1),
}
def section(a,axis,along,cross):
    if axis=="x":
        return np.median(a[(cross-175)[:,None,None],along-877+np.arange(3)[:,None]],axis=1).T
    return np.median(a[(along-176+np.arange(3)[:,None])[:,:,None],cross-876],axis=0)

def run(original,retained,trial,out):
    inputs=[registered(original)]
    inputs += [np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,trial)]
    assert all(im.shape==(259,434,3) for im in inputs)
    with open(out,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("id","station","frame","x_or_y_07","slope_07","x_or_y_16","slope_16","joint_support"))
        for k,(axis,steps,lo,hi,sign) in ZONES.items():
            along=np.array(steps)
            cross=np.arange(lo-4,hi+5)
            for name,img in zip(("ref","992","1038"),map(lum,inputs)):
                p=section(img,axis,along,cross)
                assert p.shape==(len(along),len(cross))
                a,b=(track_profiles(p,cross[0],cross[-1],sign,s) for s in (.7,1.6))
                for i,j in enumerate(along):
                    u,v=a[0][i],b[0][i]
                    h,g=a[1][i],b[1][i]
                    ok=lo<u<hi and lo<v<hi and abs(u-v)<=1 and min(h,g)>=3
                    writer.writerow((k,j,name,u,round(h,3),v,round(g,3),int(ok)))

if __name__=="__main__":
    run(*sys.argv[1:])
