"""Diagnostic only: python junction.py original.png study999.png study1001.png out.csv"""
import csv, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
A=[(1048,242),(1053,244),(1058,246),(1063,250),(1068,255),(1073,260),(1078,267),(1083,274)]
B=[(1113,307),(1117,308),(1121,310),(1125,311),(1129,313),(1133,314)]
def sample(im,x,y,a,b):
    return float(np.median(im[y+a-175:y+b-175,x-877:x-874]))
def main(original,base,trial,out):
    raw=np.array(Image.open(original).convert('RGB'))
    y,x=np.indices((259,434),dtype=float)
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
    with Path(out).open('w',newline='') as f:
        wr=csv.writer(f); wr.writerow(['id','image','x','nominal_y','tested_shift','upper','middle','lower','upper_minus_middle','lower_minus_middle'])
        for variant,z in zip(('original','999','1001'), (o,Image.open(base),Image.open(trial))):
            assert z.size==(434,259)
            im=np.array(z.convert('L'))
            for x,y in A:
                u,c,l=(sample(im,x,y,*q) for q in [(-7,-4),(-1,2),(4,7)])
                wr.writerow(['A2',variant,x,y,0,u,c,l,u-c,l-c])
            for x,y in B:
                for d in range(-2,6):
                    u,c,l=(sample(im,x,y+d,*q) for q in [(-6,-3),(-1,2),(4,7)])
                    wr.writerow(['B1',variant,x,y,d,u,c,l,u-c,l-c])
if __name__=='__main__':main(*sys.argv[1:])
