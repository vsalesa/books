"""Measure contour continuity using corridor anchors; never modifies an image."""
import csv,sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered

def trace(gray,ys,anchors,radius):
    ax=np.arange(1245,1291) if ys[0]<250 else np.arange(1097,1130)
    corridor=np.interp(ys,*zip(*anchors))
    gradients=np.diff(gray[np.asarray(ys)-175][:,np.r_[ax,ax[-1]+1]-876],axis=1)
    cost=np.full_like(gradients,-np.inf)
    previous=np.full(cost.shape,-1,int)
    for i,mid in enumerate(corridor):
        for j in np.flatnonzero(abs(ax-mid)<=radius):
            obs=min(max(gradients[i,j],0),75)-2*abs(ax[j]-mid)
            if i==0: cost[i,j]=obs; continue
            score=cost[i-1]-8*abs(ax-ax[j])
            score[abs(ax-ax[j])>3]=-np.inf
            k=int(np.argmax(score))
            previous[i,j]=k
            cost[i,j]=obs+score[k]
    assert np.isfinite(cost[-1]).any()
    k=int(np.argmax(cost[-1])); out=[]
    for i in range(len(ys)-1,-1,-1):
        out.append((int(ax[k]),round(float(gradients[i,k]),1)))
        k=previous[i,k]
    return out[::-1]

def main():
    ref=lum(registered(sys.argv[1])); base=lum(np.asarray(Image.open(sys.argv[2]).convert("RGB"),float))
    w=csv.writer(sys.stdout);w.writerow(["zone","y","ref_x","ref_slope","base_x","base_slope","ref_minus_base"])
    for zone,ys,h1,h2,r in [
       ("C4-outer",range(194,237),[(194,1274),(210,1277),(224,1273),(236,1277)],
        [(194,1278),(206,1274),(218,1265),(226,1267),(236,1273)],3),
       ("A4-outer",range(322,359),[(322,1115),(331,1117),(343,1119),(352,1118),(358,1120)],
        [(322,1101),(332,1107),(345,1114),(358,1115)],3)]:
        for y,(x,l),(b,q) in zip(ys,trace(ref,ys,h1,r),trace(base,ys,h2,r)):
            w.writerow([zone,y,x,l,b,q,x-b])
if __name__=="__main__":
    main()
