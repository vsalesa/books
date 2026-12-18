"""Audit signed edge ridges instead of judging a batch by isolated samples."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,lum
from secciones_1022 import profile

# Measurement spans cover the known edit footprint and the adjacent old edge.
STATIONS={
 'A1':('y',[(1027,288,316),(1031,288,317),(1035,289,318),(1039,290,319)],((293,301),(302,308))),
 'A3':('x',[(321,1048,1075),(325,1049,1077),(329,1050,1079),(333,1050,1079)],((1054,1063),(1064,1074))),
 'B2':('y',[(1188,286,319),(1192,287,321),(1196,291,324),(1200,294,327)],((299,306),(307,315))),
}

def main():
    a,b,c=sys.argv[1:]
    images=[registered(a),*[np.asarray(Image.open(x).convert('RGB'),float) for x in (b,c)]]
    w=csv.writer(sys.stdout);w.writerow(['id','axis','fixed','image','band','sign','position','slope'])
    for n,(axis,cuts,bands) in STATIONS.items():
        for k,lo,hi in cuts:
            for label,im in zip(('ref','992','1024'),images):
                q=np.diff(profile(lum(im),axis,k,lo,hi),prepend=np.nan)
                for j,(l,r) in enumerate(bands,1):
                    for sign,f in (('rise',np.argmax),('fall',np.argmin)):
                        ix=int(f(q[l-lo:r-lo+1]))+l
                        w.writerow([n,axis,k,label,j,sign,ix,round(float(q[ix-lo]),1)])
if __name__=='__main__':main()
