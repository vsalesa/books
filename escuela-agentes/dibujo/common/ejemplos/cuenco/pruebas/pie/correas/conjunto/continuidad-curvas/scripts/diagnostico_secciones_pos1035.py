"""Measure middle-plane curvature relative to local anchors, not absolute levels."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

# (station axis, paired samples of station and estimated transverse center).
# These are visible midtone sections, not traced boundaries.
SECTIONS={
'A1':('x',[(992,286),(1000,286),(1008,286),(1016,286)]),
'A3':('y',[(336,1070),(344,1070),(352,1071),(360,1071)]),
'A5':('x',[(1053,387),(1061,391),(1069,392),(1077,391)]),
'B2':('x',[(1178,302),(1186,304),(1194,307),(1202,310)]),
'B4':('x',[(1182,354),(1190,352),(1198,349),(1206,347)]),
'C1':('x',[(1176,214),(1184,217),(1192,220),(1200,223)]),
'C2':('y',[(231,1224),(234,1225),(237,1226),(240,1226)]),
'C3':('y',[(207,1245),(210,1246),(213,1247),(216,1248)]),
'C4':('y',[(183,1265),(187,1267),(191,1269),(195,1271)]),
'D5':('y',[(251,1256),(255,1256),(259,1257),(263,1257)]),
}
def profile(a,axis,station,center):
    d=np.arange(-6,7)
    if axis=='x':return np.median(a[center+d-175,station-877:station-874],axis=1)
    return np.median(a[station-176:station-173,center+d-876],axis=0)

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1035':np.array(Image.open(trial).convert('RGB'),float)}
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','axis','station','transverse','near','far','center_excess','integrated_excess'])
        for name,img in inputs.items():
            a=lum(img)
            for k,(axis,spec) in SECTIONS.items():
                for p,q in spec:
                    v=profile(a,axis,p,q)
                    l,r=np.median(v[:3]),np.median(v[-3:])
                    d=v[2:11]-np.linspace(l,r,9)
                    w.writerow([k,name,axis,p,q,*[round(float(z),3) for z in (l,r,np.median(d[3:6]),d.mean())]])
if __name__=='__main__':run(*sys.argv[1:])
