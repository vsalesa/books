"""Measure necessary colour-transition capacity with fixed RGB endpoints."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import registered
from secciones_rgb_pos1038 import PLANS

def run(original,retained,out):
    r=registered(original)
    b=np.asarray(Image.open(retained).convert("RGB"),float)
    assert r.shape==b.shape==(259,434,3)
    with open(out,"w",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(("id","y","channel_diff","sigma","endpoint_delta","ref_net",
                         "target_ref_mass","outside_ref_p90","total_budget","necessary_scale",
                         "retained_signed_delta","ref_signed_target","required_outside_signed"))
        for k,(rows,left,right,_,_,_,_,target) in PLANS.items():
            xx=np.arange(left-5,right+6)
            mids=xx[:-1]+.5
            within=(mids>left)&(mids<right)
            tgt=within&(mids>=target[0])&(mids<=target[1])
            outside=within&~tgt
            for y,_ in rows:
                for i,label in ((2,"R-B"),(1,"R-G")):
                    for s in (.8,1.4):
                        vals=[gaussian_filter1d(np.median(im[y-176:y-173,xx-876,0]-im[y-176:y-173,xx-876,i],axis=0),s) for im in (r,b)]
                        a,z=(left-xx[0],right-xx[0])
                        ref_d=abs(vals[0][z]-vals[0][a])
                        net=vals[1][z]-vals[1][a]
                        retained_d=abs(net)
                        signed=np.diff(vals[0])
                        g=np.abs(signed)
                        signed_target=signed[tgt].sum()
                        cap_t=g[tgt].sum()
                        cap_o=np.quantile(g[outside],.9)
                        budget=cap_t+outside.sum()*cap_o
                        scale=retained_d/budget if budget else float("inf") if retained_d else 0
                        writer.writerow([k,y,label,s,*[round(x,4) for x in (retained_d,ref_d,cap_t,cap_o,budget,scale,net,signed_target,net-signed_target)]])

if __name__=="__main__":
    run(*sys.argv[1:])
