"""Audit continuous branches before painting: ORIGINAL 999 1005 OUT.csv."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

# Fixed broad windows on C4 and A3. A2 upper-branch gates record only
# supported landmarks, deliberately excluding the competing lower crest.
A2={1040:(242,248),1045:(240,247),1050:(236,244),1055:(238,245),
    1060:(238,245),1065:(238,245),1070:(245,253),1075:(252,259)}

def main(original,base,study,out):
    inputs=(('original',read_ref(original)),('999',Image.open(base)),('1005',Image.open(study)))
    with open(out,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(('image','id','station','offset','sigma','extremum','signed_gradient','other_extremum','other_gradient'))
        for name,im in inputs:
            assert im.size==(434,259)
            src=np.asarray(im.convert('L'),dtype=float)
            for sigma in (0.7,1.0,1.4):
                gy,gx=np.gradient(gaussian_filter(src,sigma))
                for dx in (-1,0,1):
                    for x,(a,b) in A2.items():
                        g=gy[:,x+dx-876]
                        i=a+np.argmin(g[a-175:b-174])
                        c=max(b+1,248)
                        j=c+np.argmin(g[c-175:276-175])
                        writer.writerow((name,'A2',x,dx,sigma,i,round(g[i-175],3),j,round(g[j-175],3)))
                    for dy in (-1,0,1):
                        if dx!=dy:continue
                        for ident,ys,a,b,sign in (
                            ('A3',range(331,360,4),1051,1076,-1),
                            ('C4',range(207,232,2),1263,1291,1)):
                            for y in ys:
                                g=gx[y+dy-175]
                                i=a+np.argmax(sign*g[a-876:b+1-876])
                                alt=[x for x in range(a,b+1) if abs(x-i)>2]
                                j=max(alt,key=lambda x:sign*g[x-876])
                                writer.writerow((name,ident,y,dy,sigma,i,round(g[i-876],3),j,round(g[j-876],3)))

if __name__=='__main__':
    main(*sys.argv[1:])
