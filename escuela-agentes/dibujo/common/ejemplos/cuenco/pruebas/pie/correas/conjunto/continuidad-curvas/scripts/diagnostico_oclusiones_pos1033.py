"""Audit continuous signed edges in untouched corridors of the 1033 study."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered
from diagnostico_corredores_pos1033 import track

# (ID, station axis, half-open station range, transverse range, signed edge)
WINDOWS=[
 ('A4','y',351,362,1113,1128,1),
 ('A3','y',333,353,1054,1074,-1),
 ('B1','x',1136,1148,315,334,1),
 ('B2','y',309,324,1194,1211,-1),
 ('C1','x',1190,1210,220,236,1),
 ('C2','y',245,256,1228,1240,1),
 ('C4','y',207,224,1261,1268,-1),
 ('D2','y',311,323,1279,1298,1),
 ('D3','y',293,304,1268,1284,-1),
]
def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1033':np.array(Image.open(trial).convert('RGB'),float)}
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','station_axis','sigma','station','transverse','signed_step'])
        for name,img in inputs.items():
            a=lum(img)
            for zone,axis,l,u,v,t,sign in WINDOWS:
                xs=np.arange(l,u)
                # Reuse the column tracker on the transposed geometry when needed.
                shift=876-175
                ar,cs,lo,hi=(a,xs,v,t) if axis=='x' else (a.T,xs+shift,v-shift,t-shift)
                for s in [.6,1.,1.4]:
                    coord,step=track(ar,cs,lo,hi,sign,s)
                    if axis=='y':coord+=shift
                    for k,n,b in zip(xs,coord,step):
                        w.writerow([zone,name,axis,s,k,n,round(sign*b,3)])
if __name__=='__main__':run(*sys.argv[1:])
