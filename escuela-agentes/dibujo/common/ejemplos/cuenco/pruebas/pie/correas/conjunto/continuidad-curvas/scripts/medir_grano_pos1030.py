"""Audit donor grain and the obsolete edge in the retained study."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import lum,registered

REGIONS={
 'A1':[('leather',1019,1038,280,287),('skin',1019,1038,311,318),('leather_inner',1029,1038,278,283),('skin_inner',1033,1042,311,316),('old_edge',1019,1038,300,307)],
 'A4':[('leather',1101,1108,337,347),('skin',1124,1131,337,347),('skin_inner',1126,1131,340,347),('old_edge',1110,1117,337,347)]
}
def run(original,retained,out):
    inputs={'reference':registered(original),'retained':np.array(Image.open(retained).convert('RGB'),float)}
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['zone','material','source','x0','x1_exclusive','y0','y1_exclusive','sigma','median_luminance','residual_mad','residual_abs_p95','normal_gradient_abs_p95','normal_gradient_abs_max'])
        for name,img in inputs.items():
            a=lum(img)
            for s in [.6,.8,1.2]:
                d=a-gaussian_filter(a,s)
                for zone,boxes in REGIONS.items():
                    for tag,x0,x1,y0,y1 in boxes:
                        q=d[y0-175:y1-175,x0-876:x1-876]
                        p=a[y0-175:y1-175,x0-876:x1-876]
                        g=np.abs(np.diff(q,axis=0 if zone=='A1' else 1))
                        metrics=[np.median(p),np.median(abs(q-np.median(q))),
                                 np.percentile(abs(q),95),np.percentile(g,95),g.max()]
                        w.writerow([zone,tag,name,x0,x1,y0,y1,s,*map(lambda x:round(float(x),3),metrics)])
if __name__=='__main__':run(*sys.argv[1:])
