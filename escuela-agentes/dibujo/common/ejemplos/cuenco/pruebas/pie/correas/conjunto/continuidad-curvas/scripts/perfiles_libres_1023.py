"""Probe visible reaches not edited in 1023; report both gradient polarities."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,lum
from secciones_1022 import profile

STATIONS={
 'A2':('x',[(252,1036,1068),(255,1035,1068),(258,1034,1067),(261,1033,1066)]),
 'B1':('y',[(1103,290,322),(1107,291,324),(1111,291,326),(1115,292,328)]),
 'B2':('y',[(1188,286,319),(1192,287,321),(1196,291,324),(1200,294,327)]),
 'C3':('x',[(247,1226,1253),(250,1227,1254),(253,1227,1256),(256,1228,1254)]),
 'D1':('x',[(250,1267,1300),(254,1269,1301),(258,1270,1302),(262,1271,1304)]),
}

def main():
    a,b,c=sys.argv[1:]
    images=[registered(a),*[np.asarray(Image.open(x).convert('RGB'),float) for x in (b,c)]]
    w=csv.writer(sys.stdout)
    w.writerow(['id','axis','fixed','position','original','992','1023'])
    for n,(axis,cuts) in STATIONS.items():
        for k,lo,hi in cuts:
            traces=[profile(lum(im),axis,k,lo,hi) for im in images]
            for p,*values in zip(range(lo,hi+1),*traces):
                w.writerow([n,axis,k,p,*[round(float(z),1) for z in values]])
if __name__=='__main__':main()
