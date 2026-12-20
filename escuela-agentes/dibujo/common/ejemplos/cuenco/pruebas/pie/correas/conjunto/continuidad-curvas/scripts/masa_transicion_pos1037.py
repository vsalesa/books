"""Audit total variation and old/new edge mass between per-material anchors."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

REGIONS={
 'A1':('x',(1018,1020,1022,1024,1026,1028),(289,293),(307,310),(296,300),(301,305),1),
 'A4':('y',(337,339,341,342,344,346),(1102,1106),(1126,1130),(1117,1122),(1109,1115),1),
 'C4':('y',(185,187,189,191,195,199),(1252,1256),(1265,1267),(1262,1264),(1258,1261),-1),
 'D3':('y',(287,289,291),(1268,1270),(1280,1283),(1275,1278),(1271,1274),-1),
}
def measure(original,retained,trial,out):
    inputs=[lum(registered(original))]
    inputs.extend(lum(np.asarray(Image.open(p).convert("RGB"),float)) for p in (retained,trial))
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['zone','station','axis','frame','sigma','near_anchor','far_anchor','aligned_net',
                    'old_signed_mass','target_signed_mass','reverse_mass'])
        for key,(axis,stations,L,R,target,old,sign) in REGIONS.items():
            pos=np.arange(L[0]-5,R[1]+5)
            for p in stations:
                for name,img in zip(('ref','992','1037'),inputs):
                    v=(np.median(img[pos-175,p-877:p-874],axis=1) if axis=='x'
                       else np.median(img[p-176:p-173,pos-876],axis=0))
                    left,right=[np.median(v[(pos>=a)&(pos<=b)]) for a,b in (L,R)]
                    for s in (.8,1.4):
                        g=sign*np.diff(gaussian_filter1d(v,s))
                        m=pos[:-1]+.5
                        oldmass,newmass=[np.maximum(g[(m>=a)&(m<=b)],0).sum() for a,b in (old,target)]
                        reverse=np.maximum(-g[(m>L[1])&(m<R[0])],0).sum()
                        w.writerow([key,p,axis,name,s,*[f'{z:.3f}' for z in
                            (left,right,sign*(right-left),oldmass,newmass,reverse)]])
if __name__=='__main__':measure(*sys.argv[1:])
