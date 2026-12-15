"""One-sided edge diagnostic; never emits geometry or a modified drawing."""
import argparse,csv
from dataclasses import dataclass
from PIL import Image
import numpy as np
from medir_bordes import sample,detect
from buscar_tramos_medibles import BANDS,NORMALS

MIN_WINDOW=3
MAX_RANGE_PX=3.0
TESTED=('A','B','D')

@dataclass
class Station:
    strap: str
    t: float
    side: str
    station: tuple
    ref: tuple | None
    base: tuple | None
    ref_reason: str
    base_reason: str

def run(ref,base):
    for k in TESTED:
        lo,hi,first,last=BANDS[k]
        axis=np.array(NORMALS[k][first:last+1],float)
        dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(axis[:,:2],axis=0),axis=-1))]
        coords=[(t,tuple(np.interp(t,dist,axis[:,i]) for i in range(4))) for t in np.arange(0,dist[-1]+1e-9,2)]
        profiles=[(t,st,sample(ref,st,[-2,-1,0,1,2],True),sample(base,st,[-2,-1,0,1,2])) for t,st in coords]
        for side,band,sign in [('left',lo,-1),('right',hi,1)]:
            candidates=[]
            for t,st,r,b in profiles:
                a,ar=detect(r,band,sign); c,cr=detect(b,band,sign)
                candidates.append(Station(k,t,side,st,a,c,ar,cr))
            for i,row in enumerate(candidates):
                window=candidates[max(0,i-1):i+2]
                stable=(len(window)==MIN_WINDOW and all(e.ref and e.base for e in window) and all(
                    np.ptp([getattr(e,key)[0] for e in window])<=MAX_RANGE_PX for key in ('ref','base')))
                yield row,bool(stable)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('reference');p.add_argument('baseline');p.add_argument('table')
    a=p.parse_args()
    load=lambda f: np.asarray(Image.open(f).convert('RGB'),float)
    with open(a.table,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('strap','axis_px','side','x','y','nx','ny','ref_px','base_px','base_minus_ref_px','local_floor_px','stable_three','ref_reason','base_reason'))
        for e,stable in run(load(a.reference), load(a.baseline)):
            pair=e.ref is not None and e.base is not None
            cols=[round(e.ref[0],2) if e.ref else '',round(e.base[0],2) if e.base else '',
                  round(e.base[0]-e.ref[0],2) if pair else '',round(e.ref[1]+e.base[1],2) if pair else '']
            w.writerow([e.strap,round(e.t,2),e.side,*np.round(e.station,3),*cols,int(stable),e.ref_reason,e.base_reason])
if __name__=='__main__':main()
