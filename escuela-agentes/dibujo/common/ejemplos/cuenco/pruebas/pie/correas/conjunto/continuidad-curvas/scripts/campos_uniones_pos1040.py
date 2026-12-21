"""Numerical fits for four new seams. Anchor locally on the published 1040 evidence."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import lsq_linear
from lote_planos_1015 import ease,lum,registered

# For each closure: orientation, edit stations, edit normal span, seam box,
# earlier successful station band, typical dominant normal transition.
PLANS={
 "A1":("x",(1033,1044),(293,309),((1034.5,1041.5),(295,305)),
       (1026,1033),(296.5,305.5),1),
 "A4":("y",(344,350),(1108,1124),((346.5,350.5),(1111,1118)),
       (340,344),(1112.5,1121.5),1),
 "C4":("y",(200,208),(1254,1267),((202.5,206.5),(1258,1263)),
       (194,199),(1258.5,1264.5),-1),
 "D3":("y",(293,301),(1271,1283),((294.5,297.5),(1273,1279)),
       (287,292),(1271.5,1278.5),-1),
}
PROBES={"A1":(1038.5,303),"A4":(349.5,1114),"C4":(204.5,1260),"D3":(295.5,1276)}
TRAIN=(.7,1.35)
READ=(.55,1.05,1.85)

def select(x,span):
    return (x>=span[0])&(x<=span[1])

def coords(k):
    axis,aa,nn,_,okay,_,_=PLANS[k]
    return axis,np.arange(min(aa[0]-5,okay[0]-1),aa[1]+6),np.arange(nn[0]-4,nn[1]+5)

def fit(r,b,k):
    _,a,n=coords(k)
    _,aa,nn,(sa,sn),preserve,ridge,_=PLANS[k]
    normal,along=np.meshgrid(n,a,indexing="ij")
    act=(along>=aa[0])&(along<aa[1])&(normal>=nn[0])&(normal<nn[1])
    S=np.stack([ease(1-abs(normal-i)/3)*ease(1-abs(along-j)/2.8)*act
                for i in range(*nn,2) for j in range(*aa,2)])
    az,nz=a[:-1]+.5,n[:-1]+.5
    i,j=PROBES[k]
    def features(v):
        rows=[]
        for s in TRAIN:
            h=gaussian_filter(v,s)
            d,g=np.diff(h,axis=1),np.diff(h,axis=0)
            rows.extend([d[np.ix_(select(n,sn),select(az,sa))].ravel()*1.7,
                         d[np.ix_(select(n,(j-1,j+1)),select(az,(i-.5,i+.5)))].ravel()*3,
                         g[np.ix_(select(nz,ridge),select(a,(aa[0],aa[1])))].ravel()*.85])
            if k in ("C4","D3"):
                close=select(az,(aa[0]-2,aa[1]+2))
                rows.append(d[np.ix_(select(n,nn),close)].ravel()*1.7)
                side=select(nz,(nn[0],nn[1]))&~select(nz,ridge)
                rows.append(g[np.ix_(side,select(a,(aa[0],aa[1])))].ravel()*1.3)
        # Do not let fit smoothing erase structure just outside the seam.
        rows.append(np.diff(v,axis=1)[np.ix_(act.any(axis=1),act.any(axis=0)[:-1])].ravel()*.30)
        return np.concatenate(rows)
    A=np.column_stack([features(v) for v in S])
    z=features(lum(b)-r)
    design=np.vstack([A,np.eye(len(S))*.35])
    q=lsq_linear(design,-np.r_[z,np.zeros(len(S))],bounds=(-60,60),method="bvls",tol=1e-8)
    assert q.success
    d=np.tensordot(q.x,S,axes=1)
    assert not d[~act].any()
    # RGB range is a hard guard, not a way to tune the match.
    d=np.minimum(np.maximum(d,-b.min(axis=2)),255-b.max(axis=2))
    assert not d[~act].any()
    return d

def run(original,retained,trial,out):
    reference=registered(original)
    keep=np.asarray(Image.open(retained).convert("RGB"),float)
    prev=np.asarray(Image.open(trial).convert("RGB"),float)
    with open(out,"w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(("id","sigma","scope","metric","reference","retained","trial1040","proposed"))
        for k in PLANS:
            axis,a,n=coords(k)
            _,aa,nn,(sa,sn),hold,ridge,sign=PLANS[k]
            roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
            r,b,t=[im[roi] for im in (reference,keep,prev)]
            if axis=="y":
                r,b,t=[im.transpose(1,0,2) for im in (r,b,t)]
            new=t+fit(lum(r),t,k)[:,:,None]
            assert new.min()>=-1e-7 and new.max()<=255+1e-7
            p=np.rint(new)
            for s in READ:
                imgs=[gaussian_filter(lum(v),s) for v in (r,b,t,p)]
                dy=[np.diff(v,axis=1) for v in imgs]
                az,nz=a[:-1]+.5,n[:-1]+.5
                i,j=PROBES[k]
                point=[v[n==j][:,az==i].item() for v in dy]
                w.writerow((k,s,i,f"signed_seam_at_{j}",*np.round(point,4)))
                for label,ln,la in (("seam",sn,sa),("nearby",nn,(aa[0]-2,aa[1]+2))):
                    area=np.ix_(select(n,ln),select(az,la))
                    rms=[np.mean((v-dy[0])[area]**2)**.5 for v in dy]
                    w.writerow((k,s,label,"along_rmse",*np.round(rms,4)))
                g=[sign*np.diff(v,axis=0) for v in imgs]
                win=select(nz,ridge)
                for idx in np.flatnonzero(select(a,hold)|select(a,(aa[0],aa[1]-1))):
                    pk=[nz[win][np.argmax(v[win,idx])] for v in g]
                    w.writerow((k,s,a[idx],"normal_peak",*pk))
if __name__=="__main__":
    run(*sys.argv[1:])
