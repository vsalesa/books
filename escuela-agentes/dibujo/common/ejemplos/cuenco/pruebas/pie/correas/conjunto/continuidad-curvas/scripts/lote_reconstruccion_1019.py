"""1019: resample the old contour once; reconstruct interior material profiles.

Original only registers the comparison; all color comes from retained study 992.
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates, gaussian_filter
from lote_planos_1015 import X,Y,registered,asim,lum,ease
from lote_siluetas_1017 import sheet

# Axis, station positions, center of receiving section, offsets of section
# control points, luma change at each control. End values are untouched.
SECTIONS = {
    'A1':(0,[984,996,1007,1018,1028,1034],[293,293,293,293,293,296],
          [-6,-2,2,7,10],[[0,0,0,0,0],[0,-39,-25,-7,0],
          [0,-41,-49,2,0],[0,-48,-32,23,0],[0,-22,-29,22,0],[0,0,0,0,0]]),
    'A3':(1,[325,330,340,350,358,363],[1061,1062,1067,1065,1067,1069],
          [-13,-9,-5,0,5,8],[[0,0,0,0,0,0],[0,13,22,-12,6,0],
          [0,20,20,-7,10,0],[0,30,40,-4,12,0],[0,20,23,-7,11,0],[0,0,0,0,0,0]]),
    'A5':(0,[1060,1068,1072,1076,1080,1085],[392,393,393,392,392,393],
          [-8,-3,0,5,9,13],[[0,0,0,0,0,0],[0,-37,-39,8,13,0],
          [0,-53,-20,11,10,0],[0,0,-1,19,21,0],[0,-34,3,23,11,0],[0,0,0,0,0,0]]),
    'B1':(0,[1102,1106,1111,1116,1121],[303,303,303,305,306],
          [-8,-3,0,4,8],[[0,0,0,0,0],[0,37,43,9,0],
          [0,22,-11,-13,0],[0,15,28,-9,0],[0,0,0,0,0]]),
    'B4':(0,[1194,1198,1204,1208,1211],[351,351,351,350,350],
          [-5,-2,0,3,6],[[0,0,0,0,0],[0,9,42,12,0],
          [0,9,38,12,0],[0,8,25,11,0],[0,0,0,0,0]]),
    'C2':(0,[1213,1217,1223,1227,1231],[241,242,242,244,244],
          [-5,-2,1,6,10],[[0,0,0,0,0],[0,-21,-44,-35,0],
          [0,-8,-26,-42,0],[0,-15,-24,-39,0],[0,0,0,0,0]]),
    'C3':(1,[226,230,238,246,250,255],[1237,1237,1238,1237,1237,1236],
          [-8,-4,0,4,7,10],[[0,0,0,0,0,0],[0,15,31,-17,-8,0],
          [0,19,29,-25,-12,0],[0,9,24,-14,-13,0],
          [0,-16,18,-20,-15,0],[0,0,0,0,0,0]]),
}
# Tapered change in the area that has a sole face in the original but is
# effectively background in 992. Donor samples run *across* the sole face
# to keep a single plane attached to the existing sole, not a floating shadow.
SOLE_X=[1241,1247,1253,1259,1265,1269]
SOLE_Y=[354,353,352,351,349,347]
SHADE_STEPS=[-7,-3,0,3,7,11]

def bounded_curve(knots,values,grid):
    return PchipInterpolator(knots,values)(np.clip(grid,knots[0],knots[-1]))

def section(axis,stations,centers,offsets,changes):
    along,normal=(X,Y) if axis==0 else (Y,X)
    center=bounded_curve(stations,centers,along)
    per_band=np.stack([bounded_curve(stations,z,along) for z in np.asarray(changes).T])
    d=normal-center
    out=np.zeros_like(d)
    for i,(lo,hi) in enumerate(zip(offsets[:-1],offsets[1:])):
        q=(d>=lo)&(d<hi)
        p=ease((d[q]-lo)/(hi-lo))
        out[q]=per_band[i][q]*(1-p)+per_band[i+1][q]*p
    return np.repeat(out[:,:,None],3,axis=2)

def edge_replace(base):
    ys=[198,201,204,207,212,217,220,225,230,234,239,244,249,254,256,259]
    old=[1278,1278,1277,1275,1273,1268,1266,1268,1270,1273,1276,1276,1277,1281,1282,1284]
    new=[1278,1276,1277,1278,1279,1277,1276,1274,1276,1277,1280,1282,1284,1287,1288,1284]
    so=bounded_curve(ys,old,Y)-.7
    sn=bounded_curve(ys,new,Y)-.7
    left=so-np.where(Y<=231,6,4)
    right=np.maximum(so,sn)+5
    assert np.all(left<sn) and np.all(sn<right)
    coord=np.where(X<sn,left+(X-left)*(so-left)/(sn-left),so+(X-sn)*(right-so)/(right-sn))
    active=(X>left)&(X<right)&(Y>ys[0])&(Y<ys[-1])
    coord=np.where(active,coord,X)
    assert np.min(np.diff(coord,axis=1))>0
    warped=np.stack([map_coordinates(base[:,:,k],(Y-175,coord-876),order=1) for k in range(3)],axis=-1)
    return warped-base

def sole_extend(base):
    center=bounded_curve(SOLE_X,SOLE_Y,X)
    d=Y-center
    w=np.interp(d,SHADE_STEPS,[0,.70,.81,.82,.39,0])
    w*=ease((X-1241)/7)*ease((1269-X)/6)
    # From a neighboring intact sole section; don't resample generic skin or paper.
    srcx=1205+.19*(X-1253)
    srcy=356+d+.12*(srcx-1205)
    paint=np.stack([map_coordinates(base[:,:,k],(srcy-175,srcx-876),order=1) for k in range(3)],axis=-1)
    return w[...,None]*(paint-base)

def main():
    orig,base_path,dest=sys.argv[1:]
    dest=Path(dest);dest.mkdir(exist_ok=False)
    base=np.array(Image.open(base_path).convert('RGB'),float)
    assert base.shape==(*X.shape,3)
    ref=registered(orig)
    out={n:section(*p) for n,p in SECTIONS.items()}
    out['C2']*=ease((1230-X)/2)[...,None]
    out['C3']*=ease((X-1229)/2)[...,None]
    edge=edge_replace(base)
    out['C4']=np.where((Y<=231)[...,None],edge,0)
    out['D1']=np.where((Y>231)[...,None],edge,0)
    out['D4']=sole_extend(base)
    active=np.array([np.max(abs(v),axis=-1)>.55 for v in out.values()])
    assert len(out)==10
    assert active.sum(0).max()==1
    dst=np.asarray(asim(base+sum(out.values())),float)
    changed=np.any(dst!=base,axis=-1)
    assert np.all((changed[None,:,:]&active).sum(axis=(1,2))>20)
    for l,t,r,b in [(1293,206,1301,222),(1296,239,1304,255),(1245,258,1263,286),
                     (1219,354,1230,373),(1269,346,1293,361),(1034,287,1044,320)]:
        assert not changed[t-175:b-175,l-876:r-876].any(),(l,t,r,b)
    asim(dst).save(dest/'RECONSTRUCCION_1019_ESTUDIO.png',optimize=True)
    red=dst.copy();red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1019 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(dest/'RECONSTRUCCION_1019_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    for n,m in zip(out,active):
        yi,xi=np.where(m)
        boxes.append((n,max(876,871+int(xi.min())),max(175,170+int(yi.min())),
                      min(1310,882+int(xi.max())),min(434,181+int(yi.max()))))
    sheet(dest/'RECONSTRUCCION_1019_RECORTES.jpg',images,boxes,3,labels)
    key={'A1':[(996,293),(1018,293),(1028,300)],'A3':[(1055,330),(1058,342),(1059,350)],
         'A5':[(1068,390),(1072,390),(1076,398)],'B1':[(1106,302),(1116,305),(1120,306)],
         'B4':[(1198,350),(1204,350),(1208,350)],'C2':[(1217,243),(1223,244),(1227,248)],
         'C3':[(1237,230),(1238,238),(1242,250)],'C4':[(1275,204),(1275,215),(1273,227)],
         'D1':[(1277,236),(1280,247),(1282,252)],'D4':[(1247,354),(1253,354),(1259,354)]}
    sm=[gaussian_filter(lum(v),1.2) for v in (ref,base,dst)]
    with (dest/'reconstruccion_1019.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1019'])
        for n,m in zip(out,active):
            for x,y in key[n]:w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in sm]])
    print('Changed pixels:',int(changed.sum()))
if __name__=='__main__':main()
