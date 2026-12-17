"""One ten-zone study from 1009, with bounded soft face planes and protected contacts."""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
from lote_planos_1009 import X,Y,ease,registered,asim,panels
LUMA=np.array([.2126,.7152,.0722])

def face(x,y,rx,ry,angle):
    v=np.deg2rad(angle)
    dx=X-x;dy=Y-y
    q=((dx*np.cos(v)+dy*np.sin(v))/rx)**2+((dy*np.cos(v)-dx*np.sin(v))/ry)**2
    return ease(1-q)

def sat(a,n):
    return np.clip(a,-n,n)

def local(a,x,y):
    return map_coordinates(a,(y-175,x-876),order=1,mode='nearest')

def deltas(a):
    g=a@LUMA
    low=gaussian_filter(g,1.1)
    f={}
    # A1: short attached shadow keeps both the toe below and the recovered center.
    f['A1']=-49*face(956.8,302.6,12.4,6.1,-28)-12*face(951,305,5.9,2.1,-25)
    f['A1'][(X>=968)|(Y>=307.5+(960-X)*.42)]=0
    # A3: upper right face, differentiated from the brighter left skin.
    f['A3']=(42*face(1068,332.5,4.6,10.5,-8)-26*face(1063,331.5,2.9,9.5,-9)
             +19*face(1057.2,331,5.8,8,2))
    f['A3'][(Y>=342)|(X>=1076)]=0
    # A4: fill part of the misplaced trough and connect the receiver with the upper plane.
    f['A4']=31*face(1113.5,359.4,5.3,9,-14)-42*face(1121,359.2,8.2,8.5,-9)-11*face(1109,359,3.8,6,0)
    f['A4'][Y>=369]=0
    # A5: shade upstream of the fixed rim ridge, and gain a small rim face without moving it.
    f['A5']=-33*face(1060,392,7.3,5.5,-12)+27*face(1060,400,7.6,2.8,-6)
    f['A5'][(X>=1066)|(Y>=404)]=0
    # B4: replace the receiver's overly light slope only beyond the crest.
    b=face(1205.3,359.8,8.8,4.7,-8)
    f['B4']=b*sat(local(low,X,Y+4.8)-low-15,37)
    f['B4'][(Y<=353)|(X>=1210)]=0
    # C2: recover the separate left entry; never reset the successful center probes.
    f['C2']=36*face(1201.5,225.7,7.7,2.9,6)-15*face(1201.8,230,6.6,2.7,4)
    f['C2'][X>=1208]=0
    # C3: move only the two visible trajectories towards their common release.
    w=face(1237.8,235.6,9.5,5.3,-13)
    d=np.where(X<1238,1.8,3.1)
    f['C3']=w*sat(local(low,X+d,Y)-low,32)
    f['C3'][(Y>=240)|(X>=1247)]=0
    # C4: carry the inner lower face into the turn, outside the previous center.
    f['C4']=30*face(1259.0,225.9,4.8,5.3,-3)+13*face(1259.8,220.3,5.0,3.3,14)
    f['C4'][X>=1264]=0
    # D4: recover relief below the protected crest. Preserve x1257–1259.
    c=face(1265.5,339.7,7.5,5.2,-4)
    f['D4']=c*sat(local(low,X,Y-3.5)-low-23,47)
    f['D4'][(X<=1259)|(Y<=334)]=0
    # D5: shallow upper skin plane, without touching the 1009 y274 bump control.
    f['D5']=22*face(1260,269.6,6.8,4.1,-8)
    f['D5'][(X>=1267)|(Y>=273)]=0
    return f

def run(a,f):
    m={k:abs(v)>.49 for k,v in f.items()}
    protected=(((X>=1267)&(Y>=265)&(Y<=280))|((X>=1258)&(X<=1266)&(Y>=273)&(Y<=280))|
               ((X>=1229)&(X<=1247)&(Y==240))|((X>=1264)&(X<=1272)&(Y>=214)&(Y<=227))|
               ((X>=1257)&(X<=1259)&(Y>=324)&(Y<=343))|((X>=1210)&(X<=1218)&(Y>=347)&(Y<=369))|
               ((X>=1066)&(X<=1075)&(Y>=386)&(Y<=408))|((X>=968)&(X<=990)&(Y>=293)&(Y<=309)))
    assert len(m)==10 and all(z.sum()>10 for z in m.values())
    assert np.max(np.sum(np.stack([z!=0 for z in f.values()]),axis=0))==1
    assert not np.any(np.stack([z!=0 for z in f.values()]).any(0)&protected)
    return m,protected

def main():
    parser=argparse.ArgumentParser()
    for n in ('reference','base','out'):parser.add_argument(n)
    parser.add_argument('--plan',action='store_true');p=parser.parse_args()
    a=np.asarray(Image.open(p.base).convert('RGB'),float);assert a.shape==(259,434,3)
    f=deltas(a);m,hold=run(a,f)
    print({k:int(z.sum()) for k,z in m.items()})
    if p.plan:return
    b=np.clip(np.rint(a+sum(f.values())[...,None]),0,255)
    changed=np.any(a!=b,axis=-1);assert not np.any(changed & (hold|~np.stack(list(m.values())).any(0)))
    out=Path(p.out);out.mkdir(parents=True,exist_ok=True)
    asim(b).save(out/'PLANOS_1010_ESTUDIO.png')
    mark=b.copy();mark[changed]=.35*b[changed]+.65*np.array([255,20,20])
    ref=registered(p.reference)
    boxes=[]
    with (out/'zonas_1010.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['zone','changed','x_min','y_min','x_max','y_max'])
        for k,mm in m.items():
            yy,xx=np.where(changed&mm);assert len(yy)>10
            l,t,r,h=xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175
            writer.writerow([k,len(yy),l,t,r,h]);boxes.append((k,l-4,t-4,r+5,h+5))
    # Panel function is shared with 1009, but these labels must identify the new base/run.
    panels(out/'PLANOS_1010_PIE.jpg',ref,a,b,mark,[('PIE / FOOT',876,175,1310,434)],1,('ORIGINAL','1009 - CONTROL','1010 - ESTUDIO','ROJO vs 1009','SUPERPOSICION 50%'))
    panels(out/'PLANOS_1010_RECORTES.jpg',ref,a,b,mark,boxes,3,('ORIGINAL','1009 - CONTROL','1010 - ESTUDIO','ROJO vs 1009','SUPERPOSICION 50%'))
if __name__=='__main__':main()
