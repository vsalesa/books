"""A1 continuous edge transport and C4 continuation of the verified inner turn."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
from lote_planos_1015 import ease, lum, registered
from caras_ancladas_pos1039 import field, READ

# Local coordinates, normal axis first. Do not edit x1024–1025 or C4 outside.
A_N,A_S=np.arange(284,317),np.arange(1006,1044)
C_N,C_S=np.arange(1252,1274),np.arange(180,208)

def transport_a1(b):
    # New evidence shows that the same edge persists beyond x1024. Fit both
    # faces as one corridor, with a much longer exit past the measured core.
    return field("A1",A_N,A_S,b,(293,312),(1010,1038),
                 ((1011,301.5),(1013,300.5),(1017,299.5),(1020,298.5),
                  (1024,297.5),(1028,297.5),(1032,297.5),(1036,299.5),(1037,301.5)))

def continue_c4(b,donor):
    n,a=C_N,C_S
    # Carry only the verified inner upper segment; it is context, not a second correction.
    base=b.copy()
    keep=(n[:,None]<1267)&(a>=182)&(a<198)
    base[keep]=donor[keep]
    # Advance the existing inner edge along its curve and progressively reduce
    # the exaggerated basal shoulder. Blend with a slope cap rather than
    # introducing a new independent bright strip.
    shift=PchipInterpolator([195,197,198,199,201,203,205],[0,0,1.8,1.6,1,.65,0])(np.clip(a,195,205))
    normal=ease((n-1255)/5)*ease((1267-n)/2.5)
    src=n[:,None]-shift[None,:]*normal[:,None]
    p=np.stack([np.stack([np.interp(src[:,i],n,base[:,i,j]) for j in range(3)],axis=1)
                for i in range(len(a))],axis=1)
    frac=np.interp(a,[194,197,200,203,204,205],[0,0,.33,.53,.49,0])
    short=gaussian_filter(p,(1.8,0,0))
    soft=ease((n-1255)/3)*ease((1267-n)/2)
    delta=p-b+(short-p)*soft[:,None,None]*frac[None,:,None]
    assert not delta[n>=1267].any() and not delta[:,a<182].any()
    return delta

def read_frames(original,retained,donor):
    ref=registered(original)
    keep=np.asarray(Image.open(retained).convert("RGB"),float)
    prior=np.asarray(Image.open(donor).convert("RGB"),float)
    assert ref.shape==keep.shape==prior.shape==(259,434,3)
    return ref,keep,prior

def run(original,retained,donor,report):
    r,b,t=read_frames(original,retained,donor)
    with open(report,"w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n")
        w.writerow(("id","sigma","scope","metric","before","after","ref"))
        for k,n,a in (("A1",A_N,A_S),("C4",C_N,C_S)):
            roi=np.ix_(n-175,a-876) if k=="A1" else np.ix_(a-175,n-876)
            rr,bb,tt=[im[roi] for im in (r,b,t)]
            if k=="C4":
                rr,bb,tt=[im.transpose(1,0,2) for im in (rr,bb,tt)]
            p=np.rint(bb+(transport_a1(bb) if k=="A1" else continue_c4(bb,tt)))
            assert p.min()>=0 and p.max()<=255
            midpoint=n[:-1]+.5
            z=(midpoint>=296)&(midpoint<=305) if k=="A1" else (midpoint>=1258)&(midpoint<=1266)
            stations=np.arange(1018,1034) if k=="A1" else np.arange(185,200)
            cc=a[:-1]+.5
            join=(((cc>=1009)&(cc<=1015))|((cc>=1033)&(cc<=1039))) if k=="A1" else ((cc>=196)&(cc<=203))
            for s in READ:
                frames=[gaussian_filter(lum(im),s) for im in (bb,p,rr)]
                g=[np.diff(im,axis=0) for im in frames]
                sign=1 if k=="A1" else -1
                for a0 in stations:
                    col=np.flatnonzero(a==a0)[0]
                    px=[midpoint[z][np.argmax(sign*g0[z,col])] for g0 in g]
                    w.writerow((k,s,a0,"peak",*px))
                g=[np.diff(im,axis=1) for im in frames]
                nmask=(n>=293)&(n<310) if k=="A1" else (n>=1257)&(n<1267)
                errors=[np.mean((g0-g[-1])[np.ix_(nmask,join)]**2)**.5 for g0 in g[:2]]
                w.writerow((k,s,"collar","long_rmse",*np.round(errors,4),0))

if __name__=="__main__":
    run(*sys.argv[1:])
