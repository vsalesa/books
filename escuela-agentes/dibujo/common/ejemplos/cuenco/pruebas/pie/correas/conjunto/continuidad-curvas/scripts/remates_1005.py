"""Read-only registered checks, ORIGINAL 999 1005 OUT.csv."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

def main(orig,base,trial,out):
    inputs=(('original',read_ref(orig)),('999',Image.open(base)),('1005',Image.open(trial)))
    with open(out,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(('image','id','station','offset','sigma','metric','position','value'))
        for im_name,im in inputs:
            assert im.size==(434,259)
            src=np.asarray(im.convert('L'),dtype=float)
            for sigma in (0.7,1,1.4):
                z=gaussian_filter(src,sigma)
                gy,gx=np.gradient(z)
                for d in (-1,0,1):
                    for x,lo,hi in [(1063,392,399),(1066,392,399),(1069,392,399),(1072,392,399)]:
                        v=gy[:,x+d-876]
                        y=max(range(lo,hi+1),key=lambda j:v[j-175])
                        writer.writerow((im_name,'A5',x,d,sigma,'exit to footbed',y,round(v[y-175],3)))
                    for x,lo,hi in [(1195,222,228),(1200,223,230),(1205,225,232),(1210,227,234),(1215,229,236)]:
                        v=z[:,x+d-876]; g=gy[:,x+d-876]
                        y=min(range(lo,hi+1),key=lambda j:g[j-175])
                        writer.writerow((im_name,'C2',x,d,sigma,'leather drop',y,round(v[y+2-175]-v[y-2-175],3)))
                    for y in (241,244,247,250,253,256):
                        v=z[y+d-175]
                        x=max(range(1228,1237),key=lambda j:v[j-876])
                        writer.writerow((im_name,'C3',y,d,sigma,'front crest (exclude left skin)',x,round(v[x-876]-v[x+4-876],3)))
                    for y in (348,352,356,360,364,368,372):
                        g=gx[y+d-175]
                        x=max(range(1108,1124),key=lambda j:g[j-876])
                        writer.writerow((im_name,'A4',y,d,sigma,'return to receiving plane',x,round(g[x-876],3)))
                    for y in (274,277,279,282):
                        v=z[y+d-175]
                        zz=v[1264-876]-v[1254-876]
                        writer.writerow((im_name,'D5',y,d,sigma,'outer shoulder against skin','',round(zz,3)))
if __name__=='__main__':
    main(*sys.argv[1:])
