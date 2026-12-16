"""Diagnostic only: python ribbon.py ORIGINAL 999 1002 OUTPUT.csv.
Connected two-sided paths, not a reconstruction or width measurement.
"""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref
YS=range(228,241)
STATES=[(l,r) for l in range(1226,1240) for r in range(l+3,min(l+8,1241))]
def paths(im,sig,threshold):
    p=gaussian_filter(np.asarray(im.convert('L'),dtype=float),(sig*.5,sig))
    data={}
    prev={}
    longest=(0,0,[])
    for y in YS:
        curr={}
        for l,r in STATES:
            guide=float(np.interp(y,[228,232,236,240],[1237,1234.5,1232.5,1231.5]))
            center=(l+r-1)*.5
            if abs(center-guide)>3.:continue
            u=p[y-175]
            def med(a,b):return float(np.median(u[a-876:b-876]))
            mid=med(l,r); left=mid-med(l-3,l); right=mid-med(r,r+3)
            key=(l,r)
            # Do not let an uncertain cross-section bridge a gap. Limit movement
            # of either edge per row; reject greater off-diagonal jumps outright.
            if min(left,right)<threshold: continue
            best=(0,0,[])
            for dl in (-2,-1,0,1):
                for dr in (-2,-1,0,1):
                    pp=prev.get((l-dl,r-dr))
                    if pp is not None and pp[:2]>best[:2]:best=pp
            curr[key]=(best[0]+1,best[1]+min(left,right),best[2]+[(y,l,r,left,right)])
            if curr[key][:2]>longest[:2]:longest=curr[key]
        data[y]=curr
        prev=curr
    return longest[2],sum(bool(s) for s in data.values())
def run(original,base,trial,out):
    ims=[read_ref(original),Image.open(base).convert('RGB'),Image.open(trial).convert('RGB')]
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('image','sigma','threshold','all_rows_with_any_pair','longest_run','y','inside_left','inside_right_exclusive','left_contrast','right_contrast'))
        for label,z in zip(('original','999','1002'),ims):
            assert z.size==(434,259)
            for sig in (.55,.85,1.15):
                for t in (15,20,25):
                    p,n=paths(z,sig,t)
                    for y,l,r,left,right in p or [('', '', '',None,None)]:
                        w.writerow((label,sig,t,n,len(p),y,l,r,round(left,3) if left is not None else '',round(right,3) if right is not None else ''))
if __name__=='__main__':run(*sys.argv[1:])
