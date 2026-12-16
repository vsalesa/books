"""Diagnostic-only cap relative to existing knot receiver.
python ancla.py ORIGINAL 999 1002 OUTPUT.csv
"""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref
def med(p,l,t,r,b):return float(np.median(p[t-175:b-175,l-876:r-876]))
def run(original,base,trial,out):
    ims=[read_ref(original),Image.open(base).convert('RGB'),Image.open(trial).convert('RGB')]
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(('image','sigma','y','receiver_ridge_x','receiver_prominence','relative_x','above_median','below_median','below_minus_above'))
        for label,z in zip(('original','999','1002'),ims):
            assert z.size==(434,259)
            g=np.array(z.convert('L'),dtype=float)
            for sig in (.6,1.,1.4):
                p=gaussian_filter(g,sig)
                for y in range(217,225):
                    pix=p[y-175,1240-876:1250-876]
                    j=1240+int(np.argmax(pix))
                    prominence=min(float(max(pix)-pix[0]),float(max(pix)-pix[-1]))
                    for d in (-10,-8,-6,-4,-2,0,2):
                        x=j+d
                        before=med(p,x-1,y-1,x+2,y+2)
                        after=med(p,x-1,y+5,x+2,y+8)
                        w.writerow((label,sig,y,j,round(prominence,2),d,round(before,2),round(after,2),round(after-before,2)))
if __name__=='__main__':run(*sys.argv[1:])
