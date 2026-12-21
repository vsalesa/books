"""One integrated render of ten distinct local corrections, retained baseline 992."""
import csv
import sys
from pathlib import Path
import numpy as np
from lote_planos_1015 import asim,lum,X,Y
from lote_siluetas_1017 import sheet
from verificar_controles_pos1035 import MASKS,audit
import remates_transporte_pos1039 as rmt
import caras_ancladas_pos1039 as ca
import empalmar_caras_pos1039 as em
import pares_reservas_pos1039 as res
import campos_remates_pos1039 as prm
import tono_borde_d5_pos1039 as d5

LABELS=('ORIGINAL','992 RETENIDA','1040 CANDIDATA','ROJO vs 992','SUPERPOSICION 50%')
def run(original,retained,donor,out):
    dst=Path(out)
    ref,base,prior=rmt.read_frames(original,retained,donor)
    delta=np.zeros_like(base)
    owner=np.zeros(base.shape[:2],bool)
    stats,boxes=[],[]
    def add(k,axis,n,a,fn):
        roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
        sources=[im[roi] for im in (ref,base,prior)]
        if axis=="y":
            sources=[v.transpose(1,0,2) for v in sources]
        d=fn(*sources)
        if d.ndim==2:
            d=np.repeat(d[:,:,None],3,axis=2)
        if axis=="y":
            d=d.transpose(1,0,2)
        assert np.isfinite(d).all(),k
        m=(np.abs(d)>1e-8).any(axis=2)
        changed=(np.rint(base[roi]+d)!=base[roi]).any(axis=2)
        assert changed.any() and not (owner[roi]&m).any(),k
        owner[roi]|=m
        delta[roi]+=d
        stats.append((k,int(changed.sum()),round(float(np.max(abs(d))),3)))
        x,y=(a,n) if axis=="x" else (n,a)
        boxes.append((k,int(x[0]),int(y[0]),int(x[-1]+1),int(y[-1]+1)))
    add("A1","x",rmt.A_N,rmt.A_S,lambda r,b,t:rmt.transport_a1(b))
    add("C4","y",rmt.C_N,rmt.C_S,lambda r,b,t:rmt.continue_c4(b,t))
    for k in ("A4","D3"):
        axis,ar,nr,aa,nn,land,_=ca.PLANS[k]
        a,n=np.arange(*ar),np.arange(*nr)
        def face(r,b,t):
            d=em.splice(k,n,a,lum(r),b,ca.field(k,n,a,b,nn,aa,land),nn,aa)
            if k=="D3":
                # Preserve the last three rows of the distinct D5 shadow.
                taper=np.clip((n[:,None]-1272)/2,0,1)
                taper=np.maximum(taper,np.clip((a-286)/2,0,1)[None,:])
                d*=taper[:,:,None]
            return d
        add(k,axis,n,a,face)
    for k,lib in ((k,res) for k in ("B1","B2","D2")):
        axis,ar,nr,aa,nn,win=lib.PLANS[k]
        a,n=np.arange(*ar),np.arange(*nr)
        c=n[:-1]+.5; mask=np.logical_or.reduce([(c>=i)&(c<=j) for i,j in win])
        add(k,axis,n,a,lambda r,b,t:lib.fit(lum(r),lum(b),n,a,nn,aa,mask)[0])
    for k in ("A2","C3"):
        axis,ar,nr,aa,nn,win,_=prm.PLANS[k]
        a,n=np.arange(*ar),np.arange(*nr)
        c=n[:-1]+.5; mask=np.logical_or.reduce([(c>=i)&(c<=j) for i,j in win])
        add(k,axis,n,a,lambda r,b,t:prm.fit(k,lum(r),lum(b),n,a,nn,aa,mask))
    add("D5","x",d5.Y,d5.X,lambda r,b,t:d5.fit(lum(r),lum(b),b))
    assert len(set(s[0] for s in stats))==10
    v=base+delta
    assert v.min()>=-1e-7 and v.max()<=255+1e-7
    p=np.rint(v)
    c=(p!=base).any(axis=2)
    assert c.sum()==sum(s[1] for s in stats)
    guards={**MASKS,"C4_upper_outer":(X>=1267)&(Y>=180)&(Y<=204),
            "A4_exit":(X>=1104)&(X<=1129)&(Y>=350)&(Y<=353)}
    assert not any((c&m).any() for m in guards.values()),[(k,int((c&m).sum())) for k,m in guards.items()]
    controls=list(audit(base,[("CONJUNTO_1040_ESTUDIO",p)]))
    assert all(v[2]=="clear" for v in controls),controls
    dst.mkdir(parents=True,exist_ok=False)
    with (dst/"controles_1040.csv").open("w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n"); w.writerow(("trial","control","result","value","measure"))
        w.writerows(controls+[(controls[0][0],k,"clear",0,"changed pixels") for k in ("C4_upper_outer","A4_exit")])
    with (dst/"campos_1040.csv").open("w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n"); w.writerow(("id","changed_pixels","max_channel_delta"))
        w.writerows(sorted(stats))
    red=.42*base+.58*255
    red[c]=[211,38,34]
    ims=(ref,base,p,red,.5*(ref+p))
    asim(p).save(dst/"CONJUNTO_1040_ESTUDIO.png")
    sheet(dst/"CONJUNTO_1040_PIE.jpg",ims,[("PIE COMPLETO",876,175,1310,434)],1,LABELS)
    sheet(dst/"CONJUNTO_1040_RECORTES.jpg",ims,sorted(boxes),4,LABELS)
    print("changed",int(c.sum()),"controls",len(controls)+2)
if __name__=="__main__":
    run(*sys.argv[1:])
