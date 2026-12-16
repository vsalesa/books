"""Diagnostic only: python planos.py ORIGINAL 999 1001 OUTPUT.csv"""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
S={'B4':[(1178,350),(1183,353),(1188,352),(1193,349),(1198,347),(1203,345),(1208,344),(1213,341)],'D4':[(1259,332),(1264,330),(1269,326),(1274,326),(1279,325),(1284,321),(1289,318)]}
def run(original,base,trial,out):
    raw=np.array(Image.open(original).convert('RGB'))
    y,x=np.indices((259,434),dtype=float)
    a=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],a,order=1) for k in range(3)],-1))
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('id','image','x','nominal_y','dy','upper','bridge','lower','bridge_minus_upper','lower_minus_bridge'))
        for label,z in zip(('original','999','1001'),(o,Image.open(base),Image.open(trial))):
            assert z.size==(434,259)
            g=np.array(z.convert('L'))
            for key,stations in S.items():
                for x,y in stations:
                    for dy in (-1,0,1):
                        u,b,l=[float(np.median(g[y+dy+j-175:y+dy+k-175,x-877:x-874])) for j,k in ((-6,-3),(-1,2),(4,7))]
                        w.writerow((key,label,x,y,dy,u,b,l,b-u,l-b))
if __name__=='__main__':run(*sys.argv[1:])
