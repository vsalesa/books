"""Audit signed face contrasts away from previously tuned borders."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

# Half-open registered XY boxes, paired across each material transition.
PAIRS={
'A2':[(y,(1095,1099,y,y+3),(1100,1104,y,y+3)) for y in (286,289,292,295)],
'D1':[(y,(1275,1279,y,y+3),(1283,1287,y,y+3)) for y in (243,246,249,252)],
'A1':[(x,(x,x+3,282,285),(x,x+3,290,293)) for x in (1020,1025,1030,1035)],
'A5':[(x,(x,x+3,367,371),(x,x+3,375,379)) for x in (1145,1149,1153,1157)],
'B3':[(x,(x,x+3,342,346),(x,x+3,348,352)) for x in (1158,1162,1166,1170)],
'B4':[(x,(x,x+3,341,345),(x,x+3,347,351)) for x in (1219,1222,1225,1228)],
'C3':[(y,(1231,1235,y,y+3),(1240,1244,y,y+3)) for y in (220,224,228,232)],
'D5':[(y,(1253,1257,y,y+3),(1258,1262,y,y+3)) for y in (270,274,278,282)]}

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1032':np.array(Image.open(trial).convert('RGB'),float)}
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','station','from_xyxy','to_xyxy','from_median','to_median','signed_contrast'])
        for name,img in inputs.items():
            a=lum(img)
            def med(box):
                x,u,y,v=box
                return float(np.median(a[y-175:v-175,x-876:u-876]))
            for zone,pairs in PAIRS.items():
                for k,near,far in pairs:
                    p,q=med(near),med(far)
                    w.writerow([zone,name,k,' '.join(map(str,near)),' '.join(map(str,far)),round(p,3),round(q,3),round(q-p,3)])
if __name__=='__main__':run(*sys.argv[1:])
