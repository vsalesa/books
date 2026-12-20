"""Recheck local gains in A5 and D1 without transplanting historical patches."""
import csv
import sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered
from diagnostico_corredores_pos1033 import track_profiles
from trayectos_pos1038 import section

ZONES={
 "A5_shoulder":(range(365,376),1123,1145,1),
 "D1_inner":(range(242,255),1265,1275,-1),
 "D1_neighbor":(range(242,255),1272,1285,1),
}

def run(original,retained,previous,latest,out):
    inputs=[registered(original)]
    inputs += [np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,previous,latest)]
    assert all(im.shape==(259,434,3) for im in inputs)
    with open(out,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("id","y","frame","x_07","slope_07","x_16","slope_16","within_both","gap_to_ref_16"))
        for k,(rows,lo,hi,sign) in ZONES.items():
            along=np.array(rows)
            x=np.arange(lo-4,hi+5)
            ref=None
            for name,img in zip(("ref","992","1037","1038"),map(lum,inputs)):
                v=section(img,"y",along,x)
                a,b=(track_profiles(v,x[0],x[-1],sign,s) for s in (.7,1.6))
                if ref is None:
                    ref=b[0]
                for i,y in enumerate(along):
                    u,w=a[0][i],b[0][i]
                    h,g=a[1][i],b[1][i]
                    ok=lo<u<hi and lo<w<hi and abs(u-w)<=1 and min(h,g)>=3
                    writer.writerow((k,y,name,u,round(h,3),w,round(g,3),int(ok),abs(w-ref[i])))

if __name__=="__main__":
    run(*sys.argv[1:])
