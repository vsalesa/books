"""Measure four held-out zones before selecting another batch."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,lum
from secciones_1022 import profile

STATIONS={
 'A4':('x',[(331,1098,1123),(335,1100,1125),(339,1101,1127),(343,1102,1127)]),
 'B4':('y',[(1198,339,371),(1202,340,371),(1206,340,371),(1210,340,371)]),
 'C4':('x',[(200,1261,1290),(204,1261,1290),(208,1261,1290),(212,1261,1290)]),
 'D2':('x',[(305,1283,1306),(309,1282,1305),(313,1280,1304),(317,1278,1303)]),
}
def main():
 a,b,c=sys.argv[1:]
 images=[registered(a),*[np.asarray(Image.open(x).convert('RGB'),float) for x in (b,c)]]
 w=csv.writer(sys.stdout);w.writerow(['id','axis','fixed','position','original','992','1024'])
 for n,(axis,cuts) in STATIONS.items():
  for k,lo,hi in cuts:
   traces=[profile(lum(im),axis,k,lo,hi) for im in images]
   for p,*values in zip(range(lo,hi+1),*traces):
    w.writerow([n,axis,k,p,*[round(float(z),1) for z in values]])
if __name__=='__main__':main()
