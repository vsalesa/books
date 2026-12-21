"""Fit seven separate geometric/tonal corrections without rendering a study."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import LinearConstraint, minimize
from lote_planos_1015 import ease, lum, registered

# Axis, along sample range, normal sample range, editable ranges, objectives.
# Signed peaks are checked independently of the profile RMS.
PLANS={
    "A1":("x",(1013,1030),(284,315),(1017,1024),(293,308),((297.5,304.5),),1),
    "A2":("x",(1104,1118),(293,319),(1109,1113),(301,314),((304.5,306.5),(309.5,311.5)),0),
    "A4":("y",(333,355),(1099,1135),(339,350),(1105,1129),((1110.5,1126.5),),1),
    "C3":("y",(205,224),(1240,1263),(211,218),(1247,1254),((1249.5,1253.5),),0),
    "C4":("y",(191,206),(1251,1274),(198,200),(1258,1267),((1260.5,1264.5),),-1),
    "D3":("y",(282,300),(1266,1290),(287,294),(1269,1282),((1271.5,1278.5),),-1),
    "D5":("y",(262,278),(1244,1272),(266,273),(1256,1264),((1259,1263),),0),
}
FIT=(.8,1.4)
HOLD=(.65,1.15,1.65)

def fit(key,ref,base,n,a,inside_n,inside_a,target):
    nn,aa=np.meshgrid(n,a,indexing="ij")
    active=(nn>=inside_n[0])&(nn<inside_n[1])&(aa>=inside_a[0])&(aa<inside_a[1])
    train=active.any(axis=0)&(a%2==0)
    # Both C4 sections are fitted, and validation uses held scales and joins.
    if key=="C4":
        train=active.any(axis=0)
    shapes=np.stack([ease(1-abs(nn-i)/3)*ease(1-abs(aa-j)/3)*active
                     for i in range(*inside_n,2) for j in range(*inside_a,2)])
    near=np.any(active[1:]|active[:-1],axis=1)&~target
    cols=active.any(axis=0)
    collar=~cols & (a>=inside_a[0]-2)&(a<=inside_a[1]+1)
    def features(v):
        rows=[]
        for s in FIT:
            z=gaussian_filter(v,s)
            g=np.diff(z,axis=0)
            if key=="D5":
                # Relative to the unmodified skin at x1249-1254.
                tone=z[n==1260][0:1]+z[n==1261]+z[n==1262]+z[n==1263]
                tone=tone[0]/4-z[(n>=1249)&(n<=1254)].mean(axis=0)
                stay=(a>=269)&(a<=271)
                rows.extend((tone[stay],g[np.ix_(n[:-1]>=1263,cols)].ravel()*1.25))
            else:
                rows.append(g[np.ix_(target,train)].ravel())
                rows.append(g[np.ix_(near,cols)].ravel()*.55)
                rows.append(g[np.ix_(target,collar)].ravel()*.8)
                if key=="A4":
                    # Anchor the dark leather face relative to skin, rather
                    # than increasing brightness on the skin side.
                    tone=z[(n>=1106)&(n<=1117)].mean(axis=0)-z[(n>=1125)&(n<=1129)].mean(axis=0)
                    rows.append(tone[train]*.65)
        return np.concatenate(rows)
    M=np.column_stack([features(v) for v in shapes]); off=features(base-ref)
    A=np.stack([np.diff(v,axis=1).ravel() for v in shapes],axis=1)
    A=A[np.any(A,axis=1)]
    cap=float(np.quantile(np.abs(np.diff(gaussian_filter(ref,.8),axis=1)),.9))
    def fun(t):
        e=M@t+off
        return float(np.mean(e**2)+.0006*(t@t))
    def jac(t):
        return 2*M.T@(M@t+off)/off.size+.0012*t
    opt=minimize(fun,np.zeros(len(shapes)),jac=jac,method="SLSQP",
                 bounds=[(-45,45)]*len(shapes),constraints=[LinearConstraint(A,-cap,cap)],
                 options={"maxiter":250,"ftol":1e-8})
    assert opt.success, (key,opt.message)
    d=np.tensordot(opt.x,shapes,axes=1)
    assert not d[~active].any() and np.abs(np.diff(d,axis=1)).max()<=cap+1e-6
    return d

def run(original,retained,report):
    ref=lum(registered(original))
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","sigma","eval","metric","before","after","ref_value","pixels"))
        for k,(axis,a_r,n_r,edit_a,edit_n,windows,sign) in PLANS.items():
            a,n=np.arange(*a_r),np.arange(*n_r)
            roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
            r,b=ref[roi],rgb[roi]
            if axis=="y":
                r,b=r.T,b.transpose(1,0,2)
            center=n[:-1]+.5
            m=np.logical_or.reduce([(center>=i)&(center<=j) for i,j in windows])
            d=fit(k,r,lum(b),n,a,edit_n,edit_a,m)
            u=b+d[:,:,None]
            assert u.min()>=0 and u.max()<=255,k
            p=np.rint(u)
            pixels=int(np.count_nonzero(np.any(b!=p,axis=2)))
            assert pixels,k
            active=(a>=edit_a[0])&(a<edit_a[1])
            held=active&(a%2==1) if k!="C4" else active
            for s in HOLD:
                zr,zb,zp=[gaussian_filter(z,s) for z in (r,lum(b),lum(p))]
                rr,bb,pp=[np.diff(z,axis=0) for z in (zr,zb,zp)]
                for label,zone,cols in (("held","target",held),("held","neighbor",held),("join","target",~active)):
                    m2=m if zone=="target" else ~m
                    rms=[np.mean((g-rr)[np.ix_(m2,cols)]**2)**.5 for g in (bb,pp)]
                    w.writerow((k,s,label,zone,*np.round(rms,4),0,pixels))
                if sign:
                    for idx in np.flatnonzero(active):
                        peaks=[center[m][np.argmax(sign*g[m,idx])] for g in (bb,pp,rr)]
                        w.writerow((k,s,a[idx],"peak",*peaks,pixels))
                if k=="D5":
                    for idx in np.flatnonzero((a>=269)&(a<=271)):
                        tone=[z[(n>=1260)&(n<=1263),idx].mean()-z[(n>=1249)&(n<=1254),idx].mean() for z in (zb,zp,zr)]
                        w.writerow((k,s,a[idx],"tone",*np.round(tone,4),pixels))
if __name__=="__main__":
    run(*sys.argv[1:])
