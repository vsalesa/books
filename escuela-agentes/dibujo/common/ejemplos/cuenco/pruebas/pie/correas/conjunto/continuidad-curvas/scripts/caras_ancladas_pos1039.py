"""Reconstruct local faces with continuous anchors; report only, not a render."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, gaussian_filter1d
from scipy.interpolate import PchipInterpolator
from scipy.special import ndtr
from lote_planos_1015 import ease, lum, registered

# full along/normal spans; edited support; measured reference landmarks; dominant sign.
# D3 targets only the center of the inner heel turn, not its divergent exits.
PLANS={
 "A1":("x",(1009,1031),(284,317),(1012,1024),(293,310),
       ((1013,299.5),(1018,298.5),(1020,298.5),(1022,298.5)),1),
 "A4":("y",(331,356),(1096,1136),(335,350),(1104,1130),
       ((337,1114.5),(340,1118.5),(342,1119.5),(344,1119.5),(347,1120.5),(349,1117.5)),1),
 "C4":("y",(187,207),(1250,1275),(194,201),(1257,1267),
       ((194,1263.5),(196,1263.5),(198,1263.5),(200,1262.5)),-1),
 "D3":("y",(280,301),(1264,1290),(284,296),(1268,1284),
       ((286,1274.5),(288,1276.5),(290,1277.5),(292,1276.5),(294,1275.5)),-1),
}
# Narrowest physically supported fit: two material anchors and one edge.
EDGE_SIGMA={"A1":1.55,"A4":1.25,"C4":1.05,"D3":1.2}
CORE={"A1":(1018,1023),"A4":(341,348),"C4":(198,200),"D3":(288,293)}
READ=(.65,1.15,1.65)

def field(k,n,a,base,normal,along,landmarks):
    n0,n1=normal; a0,a1=along
    nn,aa=np.meshgrid(n,a,indexing="ij")
    edge=PchipInterpolator(*np.array(landmarks).T)(np.clip(a,landmarks[0][0],landmarks[-1][0]))
    # Material colors come from the retained image, outside the disputed edge.
    low=gaussian_filter1d(np.median(base[(n>=n0-3)&(n<n0)],axis=0),.9,axis=0)
    high=gaussian_filter1d(np.median(base[(n>=n1)&(n<n1+3)],axis=0),.9,axis=0)
    p=ndtr((nn-edge[None,:])/EDGE_SIGMA[k])[:,:,None]
    smooth=(1-p)*low[None,:,:]+p*high[None,:,:]
    # Preserve only bounded material texture, never the old sharp edge residual.
    texture=base-gaussian_filter(base,(.8,.8,0))
    donors=(n<n0)|(n>=n1)
    amplitude=np.quantile(np.abs(texture[donors]),.80,axis=(0,1))
    texture=np.clip(texture,-amplitude,amplitude)
    old_texture_guard=ease(abs(nn-edge[None,:])/2.)[:,:,None]
    smooth+=texture*old_texture_guard
    # Support and collar are explicit. Blend never reaches neighboring materials.
    dx=np.minimum(nn-(n0-1),n1-nn)
    dy=np.minimum(aa-(a0-1),a1-aa)
    wn=ease(dx/2.5)
    wa=ease(dy/(2. if k=="C4" else 3.5))
    w=(wn*wa)[:,:,None]
    updated=(1-w)*base+w*smooth
    assert np.array_equal(updated[(dx<=0)|(dy<=0)],base[(dx<=0)|(dy<=0)])
    assert 0<=updated.min() and updated.max()<=255
    return updated-base

def gradient(v,s):
    return np.diff(gaussian_filter(v,s),axis=0)

def run(original,retained,report):
    ref=lum(registered(original))
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","sigma","scope","metric","base","model","reference","pixels"))
        for k,(axis,a_r,n_r,along,normal,landmarks,sign) in PLANS.items():
            n,a=np.arange(*n_r),np.arange(*a_r)
            roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
            r,b=ref[roi],rgb[roi]
            if axis=="y":
                r,b=r.T,b.transpose(1,0,2)
            d=field(k,n,a,b,normal,along,landmarks)
            p=np.rint(b+d)
            count=int(np.count_nonzero(np.any(p!=b,axis=2)))
            assert count
            normal_mid=n[:-1]+.5
            z=(normal_mid>=normal[0]+2)&(normal_mid<=normal[1]-3)
            core=(a>=CORE[k][0])&(a<CORE[k][1])
            collar=(a>=along[0]-1)&(a<=along[1])&~core
            for s in READ:
                rr,bb,pp=[gradient(v,s) for v in (r,lum(b),lum(p))]
                for station in np.flatnonzero(core):
                    peaks=[normal_mid[z][np.argmax(sign*g[z,station])] for g in (bb,pp,rr)]
                    w.writerow((k,s,a[station],"peak",*peaks,count))
                for label,rng in (("core",core),("collar",collar)):
                    rmse=[np.mean((g-rr)[np.ix_(z,rng)]**2)**.5 for g in (bb,pp)]
                    w.writerow((k,s,label,"normal_rmse",*np.round(rmse,4),0,count))
                r2,b2,p2=[np.diff(gaussian_filter(v,s),axis=1) for v in (r,lum(b),lum(p))]
                am=a[:-1]+.5
                join=((am>=along[0]-1)&(am<along[0]+2.5))|((am>=along[1]-3.5)&(am<=along[1]))
                nmask=(n>=normal[0])&(n<normal[1])
                rmse=[np.mean((g-r2)[np.ix_(nmask,join)]**2)**.5 for g in (b2,p2)]
                w.writerow((k,s,"collar","long_rmse",*np.round(rmse,4),0,count))

if __name__=="__main__":
    run(*sys.argv[1:])
