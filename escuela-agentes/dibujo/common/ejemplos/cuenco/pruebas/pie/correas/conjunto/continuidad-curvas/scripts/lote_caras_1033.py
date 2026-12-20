"""One trial: eight measured face contrasts plus three longitudinal joins."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import X,Y,lum,registered,asim,ease
from lote_siluetas_1017 import sheet
from diagnostico_caras_pos1032 import PAIRS

def mean(a,b):
    x,u,y,v=b
    return float(np.median(a[y-175:v-175,x-876:u-876]))

def band(c,center,w):
    return ease(1-abs(c-center)/w)

def face(a,r,zone):
    across_x=zone in {'A2','C3','D1','D5'}
    p,q=(Y,X) if across_x else (X,Y)
    pairs=PAIRS[zone]
    ks=[k+1 for k,_,_ in pairs]
    diff=[(mean(r,b)-mean(r,c))-(mean(a,b)-mean(a,c)) for _,c,b in pairs]
    cd=[(mean(r,c)-mean(a,c)) for _,c,_ in pairs]
    n,f=[(bb[0]+bb[1]-1)/2 if across_x else (bb[2]+bb[3]-1)/2 for bb in pairs[0][1:]]
    along=ease((p-ks[0]+4)/4)*ease((ks[-1]+4-p)/4)
    d=np.interp(p,ks,np.clip(diff,-75,75))
    if zone=='D1':
        # The outer light is nearly intact in the upper stations.
        shift=np.interp(p,ks,np.clip(cd,-55,0))
        v=shift*band(q,n,4.)
        v*=ease((252-Y)/2)
    elif zone=='D5':
        v=.80*d*band(q,f,3.8)*ease((1264-X)/2)
    else:
        v=.53*d*(band(q,f,4.4)-band(q,n,4.4))
    if zone=='A2':v*=ease((298-Y)/2)
    if zone=='A5':v*=ease((X-1144)/2)
    if zone=='B3':v*=ease((353-Y)/2)
    if zone=='B4':v*=ease((X-1218)/2)
    if zone=='C3':v*=ease((235-Y)/2)
    return along*v

def section(a,r,zone):
    # Sparse relative anchors: reconstruct the value turn rather than copying texture.
    if zone=='A4':
        stations=[1114,1116,1118,1120,1122,1124,1126]
        lo,hi=336,356
    elif zone=='C2':
        stations=[234,236,237,239,241,243,245]
        lo,hi=1222,1240
    else:
        stations=[1232,1236,1240,1242,1246,1248,1250]
        lo,hi=328,364
    p,q=(Y,X) if zone=='C2' else (X,Y)
    span=np.arange(lo,hi+1)
    profiles=[]
    for k in stations:
        def line(img):
            v=img[k-175,lo-876:hi-876+1] if zone=='C2' else img[lo-175:hi-175+1,k-876]
            return gaussian_filter1d(v,1.)
        s,t=line(a),line(r)
        if zone=='A4':
            # Column-specific true return, from the strongest signed fall.
            d=np.diff(t); anchor=int(np.argmin(d[5:16]))+lo+5
            ids=sorted({lo,anchor-3,anchor,anchor+3,352,hi})
            vals=np.interp(ids,span,t-s)
            vals=np.array(vals);vals[0]=vals[-1]=0
            limit=30
        elif zone=='C2':
            ids=[1222,1226,1229,1231,1233,1236,1240]
            vals=np.interp(ids,span,t-s); vals[0]=vals[-1]=0
            limit=42
        else:
            d=np.diff(t); anchor=int(np.argmin(d[22:33]))+lo+22
            ids=sorted({lo,332,335,340,346,351,anchor,anchor+2,hi})
            # D4: keep ground beyond the measured fabric end.
            vals=np.interp(ids,span,t-s); vals[0]=vals[-1]=0
            vals[np.array(ids)>=anchor+2]=0
            limit=43
        profiles.append(gaussian_filter1d(np.interp(span,ids,np.clip(vals,-limit,limit)),.7))
    out=np.zeros_like(a)
    for i,point in enumerate(span):
        mask=(q==point)
        out[mask]=np.interp(p[mask],stations,[v[i] for v in profiles],left=0,right=0)
    out*=ease((p-stations[0])/3)*ease((stations[-1]-p)/3)
    if zone=='C2':out*=ease((1240-X)/3)*ease((Y-233)/2)
    return out*{'A4':.93,'C2':.92,'D4':.90}[zone]

def run(original,retained,out):
    base=np.array(Image.open(retained).convert('RGB'),float)
    ref=registered(original)
    a,r=lum(base),lum(ref)
    edits={k:face(a,r,k) for k in PAIRS}
    edits.update({k:section(a,r,k) for k in ('A4','C2','D4')})
    # Two distinct C regions meet at the seam in y233–234; C3 owns rows <=234.
    edits['C2'][Y<235]=0
    assert len(edits)==11
    edits={k:np.rint(v) for k,v in sorted(edits.items())}
    active=np.stack([v!=0 for v in edits.values()])
    assert active.sum(axis=0).max()==1
    future=np.clip(base+sum(edits.values())[...,None],0,255)
    changed=(future!=base).any(axis=2)
    assert not changed[((Y>=267)&(Y<=286)&(X>=1264)&(X<=1272))|((X>=1259)&(Y<=226))].any()
    red=future.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,future,red,(ref+future)*.5]
    labels=['ORIGINAL','992 RETENIDA','1033 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    out=Path(out);out.mkdir()
    asim(future).save(out/'CARAS_1033_ESTUDIO.png',optimize=True)
    boxes=[]
    with (out/'caras_1033.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','changed_pixels','station','ref_delta','992_delta','1033_delta'])
        for key,m in zip(edits,active):
            j,i=np.where(m&changed);assert i.size
            for k,near,far in PAIRS.get(key,[]):
                w.writerow([key,i.size,k,*[round(mean(v,far)-mean(v,near),3) for v in (r,a,lum(future))]])
            if key not in PAIRS:
                rules={'A4':[(1120,344,351),(1118,344,351)],'C2':[(237,1229,1231),(237,1232,1236),(243,1224,1229)],'D4':[(1240,346,351),(1242,351,355),(1242,355,360)]}
                for k,l,u in rules[key]:
                    def delta(v):
                        b=v[k-175,l-876:u+1-876] if key=='C2' else v[l-175:u+1-175,k-876]
                        b=gaussian_filter1d(b,.6)
                        return round(b[-1]-b[0],3)
                    w.writerow([key,i.size,f'{k}:{l}-{u}',*[delta(v) for v in (r,a,lum(future))]])
            boxes.append((key,i.min()+871,j.min()+170,min(i.max()+882,1310),min(j.max()+181,434)))
    sheet(out/'CARAS_1033_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(out/'CARAS_1033_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':run(*sys.argv[1:])
