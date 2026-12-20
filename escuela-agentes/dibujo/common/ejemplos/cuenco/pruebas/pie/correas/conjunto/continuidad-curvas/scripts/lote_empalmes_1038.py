"""One joined drawing experiment: all ten bounded corrections, retained colours."""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import registered, lum, asim
from lote_siluetas_1017 import sheet
from preparar_empalmes_pos1037 import preflight
from verificar_corredores_pos1037 import BOXES, GUARDS, rectangle

# Cotejo at two scales; transition windows are not physical strap widths.
PROBES={
 'A1':('x',1022,295,305,1), 'A2':('y',304,1101,1107,1),
 'A3':('y',345,1057,1067,-1), 'A4':('y',342,1111,1124,1),
 'B4':('x',1211,346,356,-1), 'C3':('y',215,1244,1250,1),
 'C4':('y',187,1257,1266,-1), 'D2':('y',276,1277,1286,1),
 'D3':('y',289,1271,1281,-1), 'D5':('y',268,1255,1264,-1),
}
def main(original,retained,out):
    dst=Path(out)
    dst.mkdir(parents=True,exist_ok=True)
    b=np.asarray(Image.open(retained).convert("RGB"),float)
    r=registered(original)
    zones=[]
    total=np.zeros(b.shape[:2],float)
    for row,field in preflight(lum(r),lum(b)):
        k=row[0]
        x0,y0,x1,y1=BOXES[k]
        ix=np.s_[y0-175:y1-174,x0-876:x1-875]
        local=b[ix]
        d=np.rint(field)
        safe=np.clip(d,-local.min(axis=2),255-local.max(axis=2))
        guard_count=np.count_nonzero(d!=safe)
        assert not total[ix].any()
        total[ix]=safe
        zones.append((k,int(np.count_nonzero(safe)),guard_count))
    assert len(zones)==10 and all(n>0 for _,n,_ in zones)
    a=b+total[...,None]
    assert np.min(a)>=0 and np.max(a)<=255
    assert np.array_equal(a[:,:,0]-a[:,:,1],b[:,:,0]-b[:,:,1])
    red=a.copy()
    changed=total!=0
    assert all(not (changed&m).any() for m in GUARDS.values())
    assert int(changed.sum())==sum(n for _,n,_ in zones)
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[r,b,a,red,(r+a)*.5]
    labels=['ORIGINAL','992 RETENIDA','1038 ESTUDIO','CAMBIOS vs 992','SUPERPOSICION 50%']
    asim(a).save(dst/'EMPALMES_1038_ESTUDIO.png',optimize=True)
    sheet(dst/'EMPALMES_1038_PIE.jpg',images,[('Pie',876,175,1310,434)],1,labels)
    boxes=[(k,max(x0-4,876),max(y0-4,175),min(x1+5,1310),min(y1+5,434)) for k,(x0,y0,x1,y1) in BOXES.items()]
    sheet(dst/'EMPALMES_1038_RECORTES.jpg',images,boxes,3,labels)
    with open(dst/'empalmes_1038.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(('id','changed','gamut_limited','sigma','frame','peak','gradient'))
        for k,n,g in zones:
            axis,p,lo,hi,sign=PROBES[k]
            for s in (.8,1.4):
                z=np.arange(lo-5,hi+6)
                for name,img in zip(('ref','992','1038'),map(lum,(r,b,a))):
                    v=np.median(img[z-175,p-877:p-874],axis=1) if axis=='x' else np.median(img[p-176:p-173,z-876],axis=0)
                    d=np.diff(gaussian_filter1d(v,s))[5:hi-lo+5]
                    i=np.argmax(sign*d)
                    w.writerow((k,n,g,s,name,lo+i+.5,round(d[i],3)))
    print(zones,int(changed.sum()))

if __name__=='__main__':main(*sys.argv[1:])
