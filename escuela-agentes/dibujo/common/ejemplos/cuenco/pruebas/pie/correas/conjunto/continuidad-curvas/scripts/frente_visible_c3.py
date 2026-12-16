"""C3 diagnostic. Usage: python frente_visible_c3.py original.png 999.png 1001.png out.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

def read_global_reference(path):
    raw=np.array(Image.open(path).convert('RGB'))
    y,x=np.indices((259,434),dtype=float)
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    return Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))

def contrasts(p,y,x):
    a=p[y-175,x-5-876:x+6-876]
    c=float(np.median(a[4:7]))
    return c-float(np.median(a[:3])),c-float(np.median(a[-3:]))

def main(original,base,trial,out):
    ims=[read_global_reference(original),*(Image.open(p).convert('RGB') for p in (base,trial))]
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('image','y','x','left_contrast','right_contrast','best_min_contrast','best_shift','fixed_pass','tolerant_pass'))
        for label,z in zip(('original','999','1001'),ims):
            assert z.size==(434,259)
            p=np.asarray(z.convert('L'))
            for y in range(225,243):
                x=int(round(np.interp(y,[228,232,236,240,242],[1237,1234.5,1232.5,1231.5,1231])))
                a,b=contrasts(p,y,x)
                score,shift=max(((min(contrasts(p,y,x+d)),d) for d in range(-2,3)),key=lambda t:(t[0],-abs(t[1]),-t[1]))
                w.writerow((label,y,x,a,b,score,shift,int(min(a,b)>=20),int(score>=20)))

if __name__=='__main__':
    main(*sys.argv[1:])
