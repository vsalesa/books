"""Check B1/B2/D2 independently from reference and retained study."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

PLANS={
    # B1 continuation beyond prior supported valley; B2 ahead of x1178;
    # D2 inner face and a separate outer control beyond x1290.
    "B1":("x",range(1155,1163),(310,342),(316.5,327.5),(334.5,339.5),-1),
    "B2":("x",range(1170,1179),(289,319),(296.5,307.5),(310.5,315.5),-1),
    "D2":("y",range(272,285),(1273,1297),(1277.5,1283.5),(1290.5,1294.5),1),
}
def sample(im,a,x,axis):
    if axis=="x":
        return np.median(im[np.ix_(x-175,np.arange(a-1,a+2)-876)],axis=1)
    return np.median(im[np.ix_(np.arange(a-1,a+2)-175,x-876)],axis=0)

def run(original,retained,out):
    r,b=map(lum,[registered(original),np.asarray(Image.open(retained).convert("RGB"),float)])
    with open(out,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","station","sigma","ref_inner_peak","ref_inner_strength","base_inner_peak",
                    "base_at_ref_peak","base_inner_strength","ref_outer_strength","base_outer_strength"))
        for k,(axis,a,q,inner,outer,sign) in PLANS.items():
            n=np.arange(*q); pos=n[:-1]+.5
            m=(pos>=inner[0])&(pos<=inner[1]); z=(pos>=outer[0])&(pos<=outer[1])
            for yy in a:
                for s in (.65,1.15,1.65):
                    rr,bb=[sign*np.diff(gaussian_filter1d(sample(im,yy,n,axis),s)) for im in (r,b)]
                    at=np.flatnonzero(m)
                    i,j=at[np.argmax(rr[m])],at[np.argmax(bb[m])]
                    w.writerow((k,yy,s,pos[i],round(rr[i],3),pos[j],round(bb[i],3),round(bb[j],3),
                                round(rr[z].max(),3),round(bb[z].max(),3)))
if __name__=="__main__":
    run(*sys.argv[1:])
