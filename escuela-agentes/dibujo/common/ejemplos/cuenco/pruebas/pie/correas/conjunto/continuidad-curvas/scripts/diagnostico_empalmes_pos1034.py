"""Measure longitudinal edge direction at both ends of a local edit."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered
from diagnostico_corredores_pos1033 import track

WINDOWS=[
 ('A4','y',345,368,1110,1129,1,351,361),
 ('B1','x',1129,1154,311,337,1,1136,1147),
 ('C1','x',1183,1218,215,240,1,1190,1209),
 ('D2','y',304,329,1278,1298,1,311,322),
]
def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1034':np.array(Image.open(trial).convert('RGB'),float)}
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','station_axis','sigma','station','transverse','strength','slope_before','slope_after','turn'])
        for name,img in inputs.items():
            a=lum(img)
            for key,axis,l,u,v,t,sg,e1,e2 in WINDOWS:
                ks=np.arange(l,u);shift=701
                ar,cs,lo,hi=(a,ks,v,t) if axis=='x' else (a.T,ks+shift,v-shift,t-shift)
                for s in (.6,1.,1.4):
                    pos,g=track(ar,cs,lo,hi,sg,s)
                    if axis=='y':pos+=shift
                    for i,k in enumerate(ks):
                        if not ((e1-2<=k<=e1+2) or (e2-2<=k<=e2+2)):continue
                        before=(pos[i]-pos[i-3])/3
                        after=(pos[i+3]-pos[i])/3
                        w.writerow([key,name,axis,s,int(k),pos[i],round(float(g[i]),3),round(before,3),round(after,3),round(after-before,3)])
if __name__=='__main__':run(*sys.argv[1:])
