"""Measure signed side-to-side contrasts in seven neighboring spans."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

# Pairs of half-open XY windows on opposite sides of the local value turn.
WINDOWS={
'A2':[(y,(x,x+3,y,y+3),(x+5,x+8,y,y+3)) for x,y in [(1097,305),(1100,309),(1103,313),(1105,317)]],
'B2':[(x,(x,x+3,y-5,y-2),(x,x+3,y+1,y+4)) for x,y in [(1181,308),(1186,311),(1191,313),(1196,317)]],
'B3':[(x,(x,x+3,y-4,y-1),(x,x+3,y+1,y+4)) for x,y in [(1152,341),(1156,340),(1160,337),(1164,335)]],
'B4':[(x,(x,x+3,y-4,y-1),(x,x+3,y+1,y+4)) for x,y in [(1214,332),(1218,333),(1222,334),(1226,335)]],
'C3':[(y,(1243,1246,y,y+3),(1250,1253,y,y+3)) for y in (214,218,222,226)],
'D5':[(y,(1253,1257,y,y+3),(1259,1263,y,y+3)) for y in (242,245,248,251)],
'D1':[(y,(x-4,x-1,y,y+3),(x+1,x+4,y,y+3)) for x,y in [(1281,254),(1283,258),(1285,262),(1287,266)]]
}
def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1034':np.array(Image.open(trial).convert('RGB'),float)}
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','station','from_xyxy','to_xyxy','from_median','to_median','contrast'])
        for name,img in inputs.items():
            a=lum(img)
            def med(box):
                x,u,y,v=box
                return float(np.median(a[y-175:v-175,x-876:u-876]))
            for zone,sp in WINDOWS.items():
                for st,left,right in sp:
                    p,q=med(left),med(right)
                    w.writerow([zone,name,st,' '.join(map(str,left)),' '.join(map(str,right)),round(p,3),round(q,3),round(q-p,3)])
if __name__=='__main__':run(*sys.argv[1:])
