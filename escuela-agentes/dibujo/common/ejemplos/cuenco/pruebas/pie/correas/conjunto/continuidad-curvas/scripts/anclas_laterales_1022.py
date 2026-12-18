"""Measure side and exit anchors without touching the 992 drawing."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,lum
from secciones_1022 import profile

# Ranges do not follow the maximum response; they are fixed before comparison.
STATIONS={
 'A4':('x',[(344,1106,1124),(348,1106,1124),(352,1107,1125),(356,1107,1125)]),
 'B4':('y',[(1219,338,365),(1222,337,364),(1225,337,364),(1228,337,364)]),
 'C1':('y',[(1172,208,231),(1176,211,234),(1180,212,237),(1184,213,239)]),
 'D2':('x',[(286,1282,1303),(290,1283,1305),(294,1283,1305),(298,1283,1305)]),
}
def main():
    a,b,c=sys.argv[1:]
    images=[registered(a),*[np.asarray(Image.open(x).convert('RGB'),float) for x in (b,c)]]
    w=csv.writer(sys.stdout)
    w.writerow(['id','axis','fixed','position','original','992','1022'])
    for n,(axis,cuts) in STATIONS.items():
        for k,lo,hi in cuts:
            traces=[profile(lum(im),axis,k,lo,hi) for im in images]
            for p,*values in zip(range(lo,hi+1),*traces):
                w.writerow([n,axis,k,p,*[round(float(z),1) for z in values]])
if __name__=='__main__':main()
