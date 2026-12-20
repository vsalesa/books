"""One ten-edit trial: shift existing transitions within curved corridors."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter1d
from lote_planos_1015 import X,Y,registered,lum,asim,ease
from lote_siluetas_1017 import sheet
from diagnostico_corredores_pos1033 import track
from diagnostico_oclusiones_pos1033 import WINDOWS

def get(a,axis,ks,lo,hi,sign):
    shift=701
    if axis=='x':return track(a,ks,lo,hi,sign,1.)
    n,g=track(a.T,ks+shift,lo-shift,hi-shift,sign,1.)
    return n+shift,g

def ramp(n,e,width,side=1.):
    return ease(.5+side*(n-e)/width)

def bell(n,e,width,side=1.):
    return ramp(n,e,2.2,side)*ease((width-side*(n-e))/max(width-1,1))

def corridor(ks,p,pad=3):
    return ease((p-ks[0])/pad)*ease((ks[-1]-p)/pad)

def zone(base,a,r,key,axis,lo,hi,v,t,sign):
    ks=np.arange(lo,hi); p,q=(X,Y) if axis=='x' else (Y,X)
    s,g=get(a,axis,ks,v,t,sign); d,h=get(r,axis,ks,v,t,sign)
    s1=np.interp(p,ks,gaussian_filter1d(s,.9))
    d1=np.interp(p,ks,gaussian_filter1d(d,.9))
    active=corridor(ks,p)
    amp=np.interp(p,ks,gaussian_filter1d(h-g,.9))
    # Smooth bounded backward warp from the measured edge; preserve texture.
    step=np.clip(s1-d1,-5.5,5.5)
    w=active*ease((12-abs(q-d1))/10)
    dc=step*w
    if key=='C4':
        w*=ease((1267-X)/2)*ease((216-Y)/2)
        dc*=ease((1267-X)/2)*ease((216-Y)/2)
    if key=='D2':
        w*=ease((Y-311)/3)
        dc*=ease((Y-311)/3)
    u=map_coordinates(a,(Y-175+(dc if axis=='x' else 0),X-876+(dc if axis=='y' else 0)),order=1,mode='nearest')
    tone=np.clip(amp,-22,24)*sign*.63*bell(q,d1,9,1)*w
    return (u-a)+tone

def run(original,retained,out):
    base=np.array(Image.open(retained).convert('RGB'),float)
    ref=registered(original);a,r=lum(base),lum(ref)
    edits={w[0]:zone(base,a,r,*w) for w in WINDOWS if w[0]!='B2'}
    assert len(edits)==8
    for key,lo,hi,v,t,sign in [('A1',1019,1041,280,296,1),('D4',1236,1247,351,363,-1)]:
        ks=np.arange(lo,hi)
        line,g=get(r,'x',ks,v,t,sign)
        tr=np.interp(X,ks,gaussian_filter1d(line,.9))
        # Tonal shaping follows one signed curve, with the opposite edge only
        # at the measured fade, not at a fixed horizontal crop boundary.
        amp=np.interp(X,ks,gaussian_filter1d(g,.8))*.78
        if key=='A1':
            v1=bell(Y,tr,6.4,1)*amp
        else:
            rec,_=get(r,'x',ks,359,364,1)
            rec=np.interp(X,ks,gaussian_filter1d(rec,.9))
            v1=-2.3*amp*ramp(Y,tr,2.3)*(1-ramp(Y,rec,2.7))
        edits[key]=corridor(ks,X,2.5)*v1
    assert len(edits)==10
    edits={k:np.rint(v) for k,v in sorted(edits.items())}
    active=np.stack([v!=0 for v in edits.values()])
    assert active.sum(axis=0).max()==1
    future=np.clip(base+sum(edits.values())[...,None],0,255)
    changed=(future!=base).any(axis=2)
    assert not changed[((Y>=267)&(Y<=286)&(X>=1264)&(X<=1272))|((X>=1267)&(Y>=207)&(Y<=224))].any()
    red=future.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,future,red,(ref+future)*.5]
    labels=['ORIGINAL','992 RETENIDA','1034 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    out=Path(out);out.mkdir()
    asim(future).save(out/'CORREDORES_1034_ESTUDIO.png',optimize=True)
    windows={w[0]:w[1:] for w in WINDOWS}
    windows.update(A1=('x',1019,1041,280,296,1),D4=('x',1236,1247,351,363,-1))
    boxes=[]
    with (out/'corredores_1034.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','changed_pixels','station','ref_coord','ref_step','992_coord','992_step','1034_coord','1034_step'])
        for key,m in zip(edits,active):
            j,i=np.where(m&changed);assert i.size
            axis,l,u,v,t,sign=windows[key];ks=np.arange(l,u)
            steps=[get(z,axis,ks,v,t,sign) for z in (r,a,lum(future))]
            for k,station in enumerate(ks):
                w.writerow([key,i.size,int(station),*[round(float(x[k]),3) for d,g in steps for x in (d,g*sign)]])
            boxes.append((key,i.min()+871,j.min()+170,min(i.max()+882,1310),min(j.max()+181,434)))
    sheet(out/'CORREDORES_1034_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(out/'CORREDORES_1034_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':run(*sys.argv[1:])
