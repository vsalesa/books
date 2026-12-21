"""One render: ten prepared disjoint corrections, always against 992."""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from lote_planos_1015 import asim,lum,registered,X,Y
from lote_siluetas_1017 import sheet
import campo_a1_pos1038 as a1
import campo_a5_pos1038 as a5
import campo_b4_pos1038 as b4
import campo_c3_pos1038 as c3
import campo_par_d1_pos1038 as d1
import campo_piel_d5_pos1038 as d5
import campos_insercion_giro_pos1038 as pair
import campos_caras_rgb_pos1038 as rgb
from verificar_controles_pos1035 import MASKS,audit

LABELS=('ORIGINAL','992 RETENIDA','1039 CANDIDATA','ROJO vs 992','SUPERPOSICION 50%')
def run(original,retained,out):
    dst=Path(out); dst.mkdir(exist_ok=True,parents=True)
    ref=registered(original)
    keep=np.asarray(Image.open(retained).convert("RGB"),float)
    assert keep.shape==ref.shape==(259,434,3)
    r,b=lum(ref),lum(keep)
    delta=np.zeros_like(keep)
    owner=np.zeros(b.shape,dtype=bool)
    stats=[]
    boxes=[]
    def add(k,x,y,fn,*,color=False,transpose=False):
        w=np.ix_(y-175,x-876)
        sources=(ref[w],keep[w]) if color else (r[w],b[w])
        d=fn(*(tuple(v.T for v in sources) if transpose else sources))
        if transpose:
            d=d.T
        if not color:
            d=np.repeat(d[:,:,None],3,axis=2)
        assert np.isfinite(d).all()
        m=(np.abs(d)>1e-8).any(axis=2)
        assert m.any() and not (owner[w]&m).any(), k
        delta[w]+=d
        owner[w]|=m
        changed=(np.rint(keep[w]+d)!=keep[w]).any(axis=2)
        assert changed.any(),k
        stats.append([k,int(changed.sum()),round(float(np.max(abs(d))),3)])
        boxes.append((k,int(x[0]),int(y[0]),int(x[-1]+1),int(y[-1]+1)))
    add("A1",a1.XS,a1.YS,lambda r,b:a1.bounded(r,b,a1.fit(r,b)))
    for k in ("A2","D3"):
        y,x,*_=pair.PLANS[k]
        add(k,np.arange(*x),np.arange(*y),lambda r,b:pair.field(k,r,b)[0],transpose=True)
    for k in ("A4","C4"):
        x,y,*_=rgb.info(k)
        add(k,x,y,lambda r,b:rgb.fit(r@rgb.MATRIX.T,b@rgb.MATRIX.T,k),color=True)
    add("A5",a5.XS,a5.YS,a5.solve)
    add("B4",b4.XS,b4.YS,lambda r,b:b4.solve(r,b)[0])
    add("C3",c3.NORMAL,c3.ALONG,lambda r,b:c3.solve(r,b)[0],transpose=True)
    add("D1",d1.NORMAL,d1.ALONG,d1.solve,transpose=True)
    add("D5",d5.XS,d5.YS,d5.solve)
    assert len(stats)==10
    f=keep+delta
    assert f.min()>=0 and f.max()<=255
    p=np.rint(f)
    changed=(p!=keep).any(axis=2)
    assert changed.sum()==sum(s[1] for s in stats)
    guards={**MASKS,"C4_upper_outer":(X>=1267)&(Y>=180)&(Y<=204),
            "A4_exit":(X>=1104)&(X<=1129)&(Y>=350)&(Y<=353)}
    assert not any((changed&m).any() for m in guards.values())
    controls=list(audit(keep,[("CONJUNTO_1039_ESTUDIO",p)]))
    assert all(v[2]=="clear" for v in controls),controls
    with (dst/"controles_1039.csv").open("w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n"); w.writerow(("trial","control","result","value","measure"))
        w.writerows(controls+[(controls[0][0],k,"clear",0,"changed pixels") for k in ("C4_upper_outer","A4_exit")])
    with (dst/"campos_1039.csv").open("w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n"); w.writerow(("id","changed_pixels","max_channel_delta"))
        w.writerows(sorted(stats))
    red=.42*keep+.58*255
    red[changed]=[211,38,34]
    ims=(ref,keep,p,red,.5*(ref+p))
    asim(p).save(dst/"CONJUNTO_1039_ESTUDIO.png")
    sheet(dst/"CONJUNTO_1039_PIE.jpg",ims,[("PIE COMPLETO",876,175,1310,434)],1,LABELS)
    sheet(dst/"CONJUNTO_1039_RECORTES.jpg",ims,sorted(boxes),4,LABELS)
    print("changed",int(changed.sum()),"controls",len(controls)+2)
if __name__=="__main__":
    run(*sys.argv[1:])
