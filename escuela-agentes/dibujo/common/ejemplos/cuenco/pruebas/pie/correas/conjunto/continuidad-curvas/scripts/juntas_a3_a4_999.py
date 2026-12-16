"""Diagnostic only: python junt.py ORIGINAL 999 1001 OUTPUT.csv"""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter1d
S={'A3':[(1055,330),(1058,336),(1059,339),(1060,342),(1060,345),(1061,348),(1061,351),(1061,354)],
   'A4':[(1117,342),(1118,346),(1117,350),(1116,354),(1116,358),(1114,362),(1113,366),(1111,370)]}
def run(original,base,trial,out):
    raw=np.array(Image.open(original).convert('RGB'))
    y,x=np.indices((259,434),dtype=float)
    a=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],a,order=1) for k in range(3)],-1))
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('id','image','y','nominal_x','low_x','low_at_search_boundary','low','left','right','left_minus_low','right_minus_low'))
        for label,z in zip(('original','999','1001'),(o,Image.open(base),Image.open(trial))):
            assert z.size==(434,259)
            g=np.array(z.convert('L'),dtype=float)
            for key,stations in S.items():
                lo,hi=(-2,8) if key=='A3' else (-4,3)
                for x,y in stations:
                    v=gaussian_filter1d(np.median(g[y-176:y-173,x-12-876:x+17-876],axis=0),.7)
                    k=int(np.argmin(v[12+lo:13+hi]))+lo
                    val=v[12+k]
                    l,r=(np.median(v[12+k+p:12+k+q]) for p,q in ((-6,-3),(4,7)))
                    w.writerow((key,label,y,x,x+k,int(k in (lo,hi)),*[round(float(e),2) for e in (val,l,r,l-val,r-val)]))
if __name__=='__main__':run(*sys.argv[1:])
