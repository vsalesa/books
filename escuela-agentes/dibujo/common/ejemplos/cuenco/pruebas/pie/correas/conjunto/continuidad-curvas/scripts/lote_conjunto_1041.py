"""One render: ten changes to the 1040 working candidate; 992 is retained."""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,asim,lum,X,Y
from lote_siluetas_1017 import sheet
from verificar_controles_pos1035 import MASKS,audit
import campos_uniones_pos1040 as seams
import campos_corredores_pos1040 as corridors

def run(original,retained,trial,out):
    dst=Path(out)
    ref=registered(original)
    keep,old=[np.asarray(Image.open(path).convert("RGB"),float) for path in (retained,trial)]
    assert ref.shape==keep.shape==old.shape==(259,434,3)
    owner=np.zeros(old.shape[:2],bool)
    change=np.zeros_like(old)
    fields,boxes=[],[]
    def add(k,axis,a,n,fn):
        roi=np.ix_(n-175,a-876) if axis=="x" else np.ix_(a-175,n-876)
        r,b=ref[roi],old[roi]
        if axis=="y":
            r,b=r.transpose(1,0,2),b.transpose(1,0,2)
        d=fn(lum(r),b,k)
        if axis=="y":
            d=d.T
        assert np.isfinite(d).all(),k
        m=np.abs(d)>1e-8
        used=(np.rint(old[roi]+d[:,:,None])!=old[roi]).any(axis=2)
        assert used.any() and not (owner[roi]&m).any(),k
        owner[roi]|=m
        change[roi]+=d[:,:,None]
        fields.append((k,int(used.sum()),round(float(np.max(abs(d))),3)))
        x,y=(a,n) if axis=="x" else (n,a)
        boxes.append((k,int(x[0]),int(y[0]),int(x[-1]+1),int(y[-1]+1)))
    for k in seams.PLANS:
        add(k,*seams.coords(k),seams.fit)
    for k in corridors.PLANS:
        add(k,*corridors.specs(k)[:3],corridors.from_rgb)
    assert len(set(r[0] for r in fields))==10
    v=old+change
    assert v.min()>=-1e-7 and v.max()<=255+1e-7
    p=np.rint(v)
    fresh=(p!=old).any(axis=2)
    assert fresh.sum()==sum(f[1] for f in fields)
    guards={**MASKS,"C4_upper_outer":(X>=1267)&(Y>=180)&(Y<=204),
            "A4_exit":(X>=1104)&(X<=1129)&(Y>=350)&(Y<=353)}
    assert not any(((p!=keep).any(axis=2)&m).any() for m in guards.values())
    controls=list(audit(keep,[("CONJUNTO_1041_ESTUDIO",p)]))
    assert all(v[2]=="clear" for v in controls),controls
    dst.mkdir(parents=True,exist_ok=False)
    with (dst/"controles_1041.csv").open("w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n"); w.writerow(("trial","control","result","value","measure"))
        w.writerows(controls+[(controls[0][0],k,"clear",0,"changed pixels") for k in ("C4_upper_outer","A4_exit")])
    with (dst/"campos_1041.csv").open("w",newline="") as fp:
        w=csv.writer(fp,lineterminator="\n"); w.writerow(("id","changed_pixels","max_channel_delta"))
        w.writerows(sorted(fields))
    red=.42*old+.58*255
    red[fresh]=[211,38,34]
    ov=.5*(ref+p)
    asim(p).save(dst/"CONJUNTO_1041_ESTUDIO.png")
    labels=("ORIGINAL","992 RETENIDA","1041 CANDIDATA","ROJO vs 1040","SUPERPOSICION 50%")
    sheet(dst/"CONJUNTO_1041_PIE.jpg",(ref,keep,p,red,ov),[("PIE COMPLETO",876,175,1310,434)],1,labels)
    labels=("ORIGINAL","1040 ANTERIOR","1041 CANDIDATA","ROJO vs 1040","SUPERPOSICION 50%")
    sheet(dst/"CONJUNTO_1041_RECORTES.jpg",(ref,old,p,red,ov),sorted(boxes),4,labels)
    print("changed",int(fresh.sum()),"controls",len(controls)+2)
if __name__=="__main__":
    run(*sys.argv[1:])
