"""Read-only, paired material samples. ORIGINAL 999 1006 OUT.csv"""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

# Direction across the visible transition; first and second are fixed anchors,
# not a measurement of material width. Sign = second minus first.
CHECKS={
 'A4':('x',[(352,1114,1119),(364,1113,1118),(367,1112,1118),(371,1112,1118)]),
 'A5':('y',[(1063,392,398),(1066,392,398),(1069,392,398),(1072,392,398)]),
 'B4':('y',[(1206,343,350),(1210,345,350),(1213,344,349)]),
 'C2':('y',[(1207,227,232),(1210,229,233),(1213,228,234),(1215,229,235)]),
 'C4':('x',[(213,1273,1279),(215,1274,1280),(219,1272,1278),(225,1270,1276),(229,1271,1277)]),
 'D4':('y',[(1259,325,332),(1264,325,331),(1269,326,332),(1274,324,331)]),
}
DONORS={
 'A4_leather_inside':(1107,1110,351,365),
 'A4_outside_plane':(1120,1124,354,365),
 'A5_leather_root':(1071,1075,375,383),
 'A5_footbed_control':(1064,1072,399,401),
 'B4_upper_leather':(1204,1208,333,340),
 'B4_receiver':(1210,1218,355,358),
 'C2_leather':(1202,1210,219,224),
 'C2_skin_control':(1205,1214,237,240),
 'C4_inner_leather':(1268,1272,205,212),
 'D4_leather':(1261,1268,314,321),
 'D4_seat':(1270,1278,332,334),
}
def main(original,base,study,out):
    inputs=(('original',read_ref(original)),('999',Image.open(base)),('1006',Image.open(study)))
    with open(out,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(('image','kind','id','station','offset','sigma','from','to','first','second','delta'))
        for label,im in inputs:
            assert im.size==(434,259)
            src=np.asarray(im.convert('L'),dtype=float)
            for name,(x,X,y,Y) in DONORS.items():
                a=src[y-175:Y-174,x-876:X-875]
                lo,med,hi=np.percentile(a,(10,50,90))
                writer.writerow((label,'donor p10/p50/p90',name,f'x{x}:{X} y{y}:{Y}','','','','',round(lo,2),round(med,2),round(hi,2)))
            for sigma in (.7,1,1.4):
                z=gaussian_filter(src,sigma)
                for k,(axis,stations) in CHECKS.items():
                    for coord,left,right in stations:
                        for d in (-1,0,1):
                            v=z[coord+d-175,:] if axis=='x' else z[:,coord+d-876]
                            origin=876 if axis=='x' else 175
                            a=float(np.median(v[left-origin-1:left-origin+2]))
                            b=float(np.median(v[right-origin-1:right-origin+2]))
                            writer.writerow((label,'paired',k,coord,d,sigma,left,right,round(a,2),round(b,2),round(b-a,2)))
if __name__=='__main__':
    main(*sys.argv[1:])
