"""Measure distinct relief/contact regions from fixed pixel coordinates."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,lum
from secciones_1022 import profile

STATIONS={
 'A1':('y',[(991,282,308),(996,282,308),(1001,282,308),(1006,282,308)]),
 'A3':('x',[(344,1049,1077),(349,1050,1078),(354,1050,1078),(359,1050,1078)]),
 'A5':('y',[(1081,383,412),(1085,382,411),(1089,381,410),(1093,380,409)]),
 'B3':('y',[(1177,332,359),(1181,333,360),(1185,334,361),(1189,335,361)]),
 'C2':('y',[(1197,217,248),(1202,218,250),(1207,220,252),(1212,222,254)]),
 'D3':('x',[(302,1266,1292),(306,1266,1292),(310,1264,1291),(314,1264,1291)]),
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
