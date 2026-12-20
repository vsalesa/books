"""One ten-edit volume study, using anchored profiles inside each material."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from lote_planos_1015 import X,Y,registered,lum,asim,ease
from lote_siluetas_1017 import sheet
from diagnostico_secciones_pos1035 import SECTIONS,profile
from verificar_controles_pos1035 import MASKS

SPECS={
    'A1':(5.3,5.6,32,5), 'A3':(4.0,7.3,29,5), 'A5':(5.1,4.0,34,4),
    'B2':(4.1,5.5,23,5), 'B4':(3.8,4.8,36,4),
    'C1':(6.7,4.1,29,4), 'C2':(4.7,4.3,25,3),
    'C3':(5.0,4.1,37,2), 'C4':(4.4,3.8,33,2), 'D5':(6.8,4.8,23,4),
}
def i(p,ks,vs):
    return PchipInterpolator(ks,vs)(np.clip(p,ks[0],ks[-1]))
def score(a,axis,station,center):
    v=profile(a,axis,station,center)
    anchor=np.linspace(np.median(v[:3]),np.median(v[-3:]),9)
    return float(np.median((v[2:11]-anchor)[3:6]))
def field(a,r,k):
    axis,ss=SECTIONS[k];p,q=(X,Y) if axis=='x' else (Y,X)
    lo,hi,limit,pad=SPECS[k]
    ks,centers=zip(*ss)
    delta=[np.clip(.75*(score(r,axis,z,q0)-score(a,axis,z,q0)),-limit,limit) for z,q0 in ss]
    if k=='C4':
        # The large well is inside the upper fold, not outside the silhouette.
        centers=tuple(min(c,1265.8) for c in centers)
        delta[-1]=0;delta[0]*=.4
    if k=='A5':delta[1]=0
    if k=='A3':delta[-1]=0
    if k=='D5':delta[0]=0
    center=i(p,ks,centers)
    t=q-center
    wn=np.where(t<0,lo,hi)
    # Finite, slope-zero dome with two fixed cross-section boundaries.
    wave=np.maximum(0,1-(t/wn)**2)**2
    ramp=i(p,[ks[0]-pad,*ks,ks[-1]+pad],[0,*delta,0])
    f=ramp*wave
    if k=='A3':f*=ease((X-1066)/2)
    if k=='A5':f*=ease((X-1059)/2)
    if k=='C1':f*=ease((226-Y)/2)
    if k=='C2':f*=ease((242-Y)/2)
    if k=='C3':f*=ease((1254-X)/2)
    if k=='C4':f*=ease((1267-X)/2)
    if k=='D5':f*=ease((1264-X)/2)
    return f

def run(original,retained,out):
    base=np.array(Image.open(retained).convert('RGB'),float)
    ref=registered(original);a,r=lum(base),lum(ref)
    edits={k:np.rint(field(a,r,k)) for k in sorted(SECTIONS)}
    assert len(edits)==10
    active=np.stack([v!=0 for v in edits.values()])
    assert active.sum(axis=0).max()==1
    future=np.clip(base+sum(edits.values())[...,None],0,255)
    changed=(future!=base).any(axis=2)
    assert all(not changed[m].any() for m in MASKS.values())
    red=future.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,future,red,(ref+future)*.5]
    labels=['ORIGINAL','992 RETENIDA','1036 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    out=Path(out);out.mkdir()
    asim(future).save(out/'VOLUMEN_1036_ESTUDIO.png',optimize=True)
    b=lum(future); boxes=[]
    with (out/'volumen_1036.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','changed_pixels','station','transverse','ref','992','1036'])
        for key,m in zip(edits,active):
            j,i=np.where(m&changed);assert i.size
            axis,ss=SECTIONS[key]
            for k,q in ss:
                w.writerow([key,i.size,k,q,*[round(score(v,axis,k,q),3) for v in (r,a,b)]])
            boxes.append((key,i.min()+871,j.min()+170,min(i.max()+882,1310),min(j.max()+181,434)))
    sheet(out/'VOLUMEN_1036_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(out/'VOLUMEN_1036_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':run(*sys.argv[1:])
