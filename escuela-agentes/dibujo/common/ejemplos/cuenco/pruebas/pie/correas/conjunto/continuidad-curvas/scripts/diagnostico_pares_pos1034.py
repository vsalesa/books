"""Measure both cord legs and contact continuity. No drawing or texture edits."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d, label
from lote_planos_1015 import lum,registered

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1034':np.array(Image.open(trial).convert('RGB'),float)}
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','station','setting','measure_1','measure_2','measure_3','measure_4','measure_5','measure_6'])
        for name,img in inputs.items():
            a=lum(img)
            wins=([(1225,1230),(1230,1234),(1234,1239),(1239,1245)] if name=='reference'
                  else [(1225,1230),(1230,1235),(1235,1240),(1240,1247)])
            for y in range(245,266):
                for s in (.6,1.,1.4):
                    g=np.diff(gaussian_filter1d(a[y-175,1222-876:1250-876],s))
                    starts=np.arange(1222,1249)+.5
                    edges=[]
                    for i,(l,r) in enumerate(wins):
                        ix=np.flatnonzero((starts>=l)&(starts<r))
                        ix=ix[(g[ix] if i in (0,2) else -g[ix]).argmax()]
                        edges.append(float(starts[ix]) if abs(g[ix])>=2 and (g[ix]>0)==(i in (0,2)) else None)
                    width=lambda b,c:None if None in (edges[b],edges[c]) else edges[c]-edges[b]
                    w.writerow(['C2',name,y,s,*edges,width(0,1),width(2,3)])
            area=a[329-175:370-175,1228-876:1257-876]
            # Count distal dark pixels connected to the upper sole seed.
            for threshold in (150,165,180,195):
                labs,n=label(area<=threshold)
                seeds=set(labs[:4].ravel())-{0}
                for y in (347,351,355,359,363):
                    ix=y-329
                    band=labs[ix:ix+3]
                    w.writerow(['D4',name,y,threshold,int((band>0).sum()),int(np.isin(band,list(seeds)).sum()),round(float(np.median(area[ix:ix+3])),3),len(seeds),'',''])
if __name__=='__main__':run(*sys.argv[1:])
