"""Diagnostic only: python sombra.py ORIGINAL STUDY999 STUDY1001 OUTPUT.csv"""
import csv, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter1d

def ref(path):
    raw=np.array(Image.open(path).convert('RGB'))
    y,x=np.indices((259,434),dtype=float)
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    return Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))

def run(original,base,trial,out):
    with Path(out).open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('image','y','skin_anchor','trough_x','trough_depth','reach20','reach50','reach80','outer_depressions20'))
        for label,z in zip(('original','999','1001'),(ref(original),Image.open(base),Image.open(trial))):
            assert z.size==(434,259)
            im=np.array(z.convert('L'),dtype=float)
            for y in range(259,284):
                g=gaussian_filter1d(np.median(im[y-176:y-173,1253-876:1281-876],axis=0),.8)
                trough=int(np.argmin(g[16:26]))+16
                anchor=float(np.median(g[:7]))
                dep=anchor-g[trough]
                widths=[]
                outer=0
                if dep>=24 and 16<trough<25 and np.max(g[trough+1:trough+4])-g[trough]>=6:
                    for frac in (.2,.5,.8):
                        test=anchor-g>=dep*frac
                        k=trough
                        while k>0 and test[k-1]: k-=1
                        if frac==.2:
                            outer=int(np.count_nonzero(test[:k]))
                        widths.append(trough-k if k>0 else '')
                else: widths=['']*3;outer=''
                w.writerow((label,y,round(anchor,2),1253+trough,round(dep,2),*widths,outer))
if __name__=='__main__':run(*sys.argv[1:])
