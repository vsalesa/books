"""Look for new repeatably measurable width stations, not new painted variants."""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image
from medir_bordes import sample as scan, detect
from lote_anchos_981 import NORMALS

# Search corridors are deliberately broad and the knot/overlaps are excluded.
# Orientation and center are interpolated from the frozen historical normals,
# not fitted to one image. Both clean images receive exactly the same stations.
BANDS={
 'A':((-38,-7),(12,38),0,3),
 'B':((-31,-9),(6,26),0,3),
 'C':((-24,-2),(3,24),0,3),
 'D':((-20,0),(0,23),0,3),
}

def observed(a,st,key,ref=False):
    prof=scan(a,st,[-2,-1,0,1,2],ref or None)
    a0,why0=detect(prof,BANDS[key][0],-1)
    a1,why1=detect(prof,BANDS[key][1],1)
    if a0 and a1:
        return np.asarray((a0[0],a1[0])),(a0[1],a1[1]),'pair'
    return None,None,'left: '+why0+'; right: '+why1

def stable(windows):
    return len(windows)==3 and all(w[3] is not None and w[4] is not None for w in windows) and all(
        np.max(np.ptp(np.stack([v[j] for v in windows]),axis=0))<=3.0
        for j in (3,4)
    )

def search(ref,base,dest):
    rec=[]
    for key in NORMALS:
        tracks=np.asarray(NORMALS[key],float)
        first,last=BANDS[key][2:]
        tracks=tracks[first:last+1]
        dist=np.concatenate(([0],np.cumsum(np.linalg.norm(np.diff(tracks[:,:2],axis=0),axis=-1))))
        results=[]
        for t in np.arange(0,dist[-1]+.01,2.0):
            st=tuple(np.interp(t,dist,tracks[:,k]) for k in range(4))
            r,ru,why_r=observed(ref,st,key,True)
            b,bu,why_b=observed(base,st,key)
            results.append((key,t,st,r,b,ru,bu,why_r,why_b))
        for i,row in enumerate(results):
            is_stable=i>0 and i+1<len(results) and stable(results[i-1:i+2])
            rec.append((*row,is_stable))
    with open(dest,'w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['strap','axis_distance_px','x','y','nx','ny','ref_left','ref_right','study_left','study_right','ref_width','study_width','reason_ref','reason_study','stable_three'])
        for key,t,st,r,b,ru,bu,wr,wb,stable_three in rec:
            fmt=lambda v:tuple(round(q,2) for q in v) if v is not None else ('','')
            wid=lambda v:round(v[1]-v[0],2) if v is not None else ''
            writer.writerow([key,round(t,1),*np.round(st,3),*fmt(r),*fmt(b),wid(r),wid(b),wr,wb,int(stable_three)])
            if stable_three: print(key,t,tuple(np.round(st,2)),fmt(r),fmt(b),wid(r),wid(b))
    print('search scans',len(rec),'persistent pairs',sum(row[-1] for row in rec))
    return rec

if __name__=='__main__':
    source,b,out=map(Path,sys.argv[1:]); read=lambda p:np.asarray(Image.open(p).convert("RGB"),float)
    search(read(source),read(b),out)
