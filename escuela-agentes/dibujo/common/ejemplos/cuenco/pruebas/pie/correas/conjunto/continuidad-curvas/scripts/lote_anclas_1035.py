"""One eleven-edit trial with unchanged cord and support anchors."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates, gaussian_filter1d
from lote_planos_1015 import X,Y,registered,lum,asim,ease
from lote_siluetas_1017 import sheet
from diagnostico_corredores_pos1033 import track
from diagnostico_vecinos_pos1034 import WINDOWS
from diagnostico_anclaje_pos1034 import cord

P={ 
 'A2':('y',1.,4.7,30), 'B2':('x',1.,6.0,28), 'B3':('x',1.,5.3,36),
 'B4':('x',1.,5.0,26), 'C3':('y',1.,4.8,25), 'D1':('y',-1.,4.5,31),
 'D5':('y',1.,4.2,25),
}
def med(a,b):
    x,u,y,v=b
    return float(np.median(a[y-175:v-175,x-876:u-876]))
def pair(a,b,c):return med(a,c)-med(a,b)
def wing(q,center,width):
    return ease(1-((q-center)/width)**2)
def interpol(p,ks,z):
    return PchipInterpolator(ks,z)(np.clip(p,ks[0],ks[-1]))
def ribbon(a,r,k):
    axis,side,width,limit=P[k]
    p,q=(X,Y) if axis=='x' else (Y,X)
    pairs=WINDOWS[k]
    ii=2 if axis=='x' else 0
    side_idx=2 if side>0 else 1
    ks=[i+1 for i,_,_ in pairs]
    center=[(z[side_idx][ii]+z[side_idx][ii+1]-1)/2 for z in pairs]
    vals=[np.clip((pair(r,b,c)-pair(a,b,c))*side*.60,-limit,limit) for _,b,c in pairs]
    f=interpol(p,[ks[0]-5,*ks,ks[-1]+5],[0,*vals,0])
    band=wing(q,interpol(p,ks,center),width)
    field=f*band
    if k=='C3':field*=ease((230-Y)/2)
    if k=='D5':field*=ease((1264-X)/2)
    if k=='D1':field*=ease((X-1275)/2)
    if k=='B4':field*=ease((340-Y)/2)
    return field
def shift(a,x,y):
    return map_coordinates(a,(Y-175+y,X-876+x),order=1,mode='nearest')-a
def tangent(a,k):
    ks,off,yr=( [1134,1139,1144,1149,1153,1157],[0,0,.4,1.5,.9,0],(312,335)) if k=='B1' else ([1187,1193,1200,1207,1213,1218,1222],[0,0,.6,1.8,2.1,1.2,0],(217,243))
    xs=np.arange(ks[0],ks[-1]+1)
    y,g=track(a,xs,*yr,1,1)
    edge=np.interp(X,xs,gaussian_filter1d(y,1.4))
    delta=-interpol(X,ks,off)*wing(Y,edge,8)
    return shift(a,0,delta)
def rope(a):
    ks=[243,246,250,253,257,258]
    # A single common shift for both branches, with zero position and slope at the fixed bottom.
    dx=interpol(Y,ks,[0,.15,1.1,1.2,0,0])
    mid=interpol(Y,[243,250,258],[1233,1233,1234])
    dx*=ease((14-abs(X-mid))/5)
    return shift(a,dx,0)
def support(a):
    xs=np.arange(1235,1250)
    y,g=track(a,xs,326,350,1,1)
    e=np.interp(X,xs,gaussian_filter1d(y,.9))
    return interpol(X,[1235,1238,1240,1244,1249],[0,3,7,5,0])*wing(Y,e-2.8,2.6)
def run(original,retained,out):
    base=np.array(Image.open(retained).convert('RGB'),float)
    ref=registered(original);a,r=lum(base),lum(ref)
    edits={k:ribbon(a,r,k) for k in WINDOWS}
    edits.update(B1=tangent(a,'B1'),C1=tangent(a,'C1'),C2=rope(a),D4=support(a))
    assert len(edits)==11
    edits={k:np.rint(v) for k,v in sorted(edits.items())}
    active=np.stack([v!=0 for v in edits.values()])
    assert active.sum(axis=0).max()==1
    future=np.clip(base+sum(edits.values())[...,None],0,255)
    changed=(future!=base).any(axis=2)
    assert not changed[((Y>=258)&(Y<=265)&(X>=1219)&(X<=1247))|((Y>=351)&(X>=1235)&(X<=1249))|((Y>=242)&(Y<=253)&(X>=1264)&(X<=1272))].any()
    red=future.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,future,red,(ref+future)*.5]
    labels=['ORIGINAL','992 RETENIDA','1035 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    out=Path(out);out.mkdir()
    asim(future).save(out/'ANCLAS_1035_ESTUDIO.png',optimize=True)
    b=lum(future); boxes=[]
    with (out/'anclas_1035.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','changed_pixels','metric','station','ref','992','1035'])
        for key,m in zip(edits,active):
            j,i=np.where(m&changed);assert i.size
            for k,left,right in WINDOWS.get(key,[]):
                w.writerow([key,i.size,'signed_luma',k,*[round(pair(v,left,right),3) for v in (r,a,b)]])
            if key in ('B1','C1'):
                ks=np.arange(1134,1158) if key=='B1' else np.arange(1187,1223)
                yr=(312,336) if key=='B1' else (217,243)
                paths=[track(v,ks,*yr,1,1)[0] for v in (r,a,b)]
                for k,st in enumerate(ks):
                    w.writerow([key,i.size,'ridge_y',st,*[round(v[k],3) for v in paths]])
            if key=='C2':
                ca=[cord(v,1) for v in (r,a,b)]
                for k,y in enumerate(ca[0][0]):
                    for j0,t in ((0,'left_axis'),(1,'right_axis')):
                        w.writerow([key,i.size,t,y,*[v[1][k,j0] for v in ca]])
            if key=='D4':
                ks=np.arange(1235,1250);paths=[track(v,ks,326,350,1,1)[0] for v in (a,b)]
                for k,x in enumerate(ks):
                    w.writerow([key,i.size,'ridge_y',x,'',*[v[k] for v in paths]])
                    yc=int(paths[0][k]);x0=x-876;y0=yc-175
                    measure=lambda v:round(float(np.median(v[y0-3:y0,x0])-np.median(v[y0+1:y0+4,x0])),3)
                    w.writerow([key,i.size,'contact_luma',x,'',measure(a),measure(b)])
            boxes.append((key,i.min()+871,j.min()+170,min(i.max()+882,1310),min(j.max()+181,434)))
    sheet(out/'ANCLAS_1035_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(out/'ANCLAS_1035_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':run(*sys.argv[1:])
