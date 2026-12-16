"""Diagnostic-only: python roles.py ORIGINAL 999 1002 CSV."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks
from lote_perfiles_1001 import read_ref
C={'B1':[(1109,305),(1113,307),(1117,308),(1121,310),(1125,311),(1129,313),(1133,314),(1136,316)],
   'C2':[(1197,231),(1200,232),(1203,233),(1206,234),(1209,235),(1212,236),(1215,238)]}
def assess(v,center,lo,hi,sig):
    a=gaussian_filter1d(v,sig)
    g=np.gradient(a)
    k=center+np.argmax(g[center+lo:center+hi+1])+lo
    if k in (center+lo,center+hi):return (k,g[k],None,None,None,None)
    valley=[i for i in find_peaks(-a)[0] if k-7<=i<=k-1]
    if not valley:return (k,g[k],None,None,None,None)
    j=min(valley,key=lambda y:a[y])
    up=np.median(a[j-5:j-2]); down=np.median(a[k+2:k+5])
    return k,g[k],j,float(up-a[j]),float(down-a[j]),float(a[j])
def run(original,base,trial,out):
    ims=[read_ref(original),Image.open(base).convert('RGB'),Image.open(trial).convert('RGB')]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(('zone','image','x','nominal_y','sigma','rise_y','rise_gradient','valley_y','valley_to_leather','valley_to_receiver','valley_luma'))
        for label,z in zip(('original','999','1002'),ims):
            assert z.size==(434,259)
            g=np.array(z.convert('L'),dtype=float)
            for key,stations in C.items():
                lo,hi=(-2,9) if key=='B1' else (-6,7)
                for x,y in stations:
                    v=np.median(g[:,x-878:x-873],axis=1)
                    for sig in (.8,1.15,1.5):
                        k,pk,j,left,right,bot=assess(v,y-175,lo,hi,sig)
                        w.writerow((key,label,x,y,sig,k+175,round(pk,2),j+175 if j is not None else '',*[round(z,2) if z is not None else '' for z in (left,right,bot)]))
if __name__=='__main__':run(*sys.argv[1:])
