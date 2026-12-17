"""One ten-zone study. Usage: python lote_caras_1005.py 999.png 1004.png ORIGINAL.png OUT
Curved contact surfaces own the complete interval between both preserved faces.
Reference is used for registration/cotejo only, never as pigment.
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter, label
from lote_perfiles_1001 import read_ref
from lote_formas_1003 import montage

# Axis across contact, through stations: (along, left/top guard, contact 1,
# contact 2, right/bottom guard). Values are offsets from a material donor
# on the unmodified study, not from the source image.
SURFACES = {
 'A2':('y',[(1048,235,241,247,256),(1052,235,241,248,256),(1056,235,242,250,258),(1060,237,245,251,260)],'first',(+9,-21)),
 'A3':('x',[(340,1054,1064,1068,1073),(345,1054,1065,1070,1073.4),(349,1054,1065.8,1070,1073.5),(354,1054,1066.4,1070.7,1073.6)],'last',(-43,-9)),
 'A5':('y',[(1065,379,382.4,386,395),(1067,379,384,389,395),(1070,379,384.3,390,395),(1073,380,386,390,395)],'first',(-24,-3)),
 'B1':('y',[(1110,301,305,308,314.5),(1114,301,306,309,314.5),(1118,302,307,310,314.5),(1123,303,308,311,314.5)],'first',(+9,-32)),
 'B4':('y',[(1194,340,344.5,348,354.5),(1198,339,344.4,348,354.5),(1206,339,343.6,347,354.5),(1214,338,343,346,354)],'last',(-46,-22)),
 'C2':('y',[(1196,220,224,228,237),(1199,219,224,229,237),(1203,220,225,230,237),(1207,221,226,231,237)],'first',(+2,-26)),
 'C3':('x',[(240,1226.5,1232.7,1236.2,1240.5),(244,1226.5,1231.7,1235.6,1240.5),(248,1226.5,1230.7,1235.2,1240.5),(252,1227,1230.4,1235.4,1240.5)],'last',(+26,-29)),
 'C4':('x',[(215.5,1262,1266,1271,1274),(219,1262,1266.4,1271.6,1274),(223,1262,1267,1272,1274),(226,1262,1267.6,1272.5,1274)],'first',(+7,+18)),
 'D4':('x',[(325.5,1250.5,1255,1259,1265),(328,1250.5,1253.8,1258.9,1265),(331,1250.5,1253.5,1258.7,1265),(334,1251,1254.3,1258.9,1265)],'last',(-31,-5)),
 'D5':('x',[(271.5,1252,1255.5,1260.5,1266.4),(273,1252,1255.4,1260.4,1266.4),(275,1252,1255.8,1260.7,1266.3),(277,1252,1255.9,1261,1266.3)],'first',(-6,+7)),
}

def eased(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)

def main(path_base,path_prev,path_ref,out):
    base=Image.open(path_base).convert("RGB")
    previous=Image.open(path_prev).convert("RGB")
    reference=read_ref(path_ref).convert("RGB")
    assert base.size==previous.size==reference.size==(434,259)
    stock=np.asarray(base,dtype=float)
    prev=np.asarray(previous,dtype=float)
    y,x=np.meshgrid(np.arange(175,434),np.arange(876,1310),indexing='ij')
    a=stock.copy()
    # Carry verified outer and upper fragments for C4 and D5, only inside owned
    # windows. C4 outer remnant is a donor, not a second line or a global warp.
    blend=eased((y-215)/3)*eased((233-y)/4)*eased((x-1271)/3)*eased((1285-x)/3)
    c4=blend>0
    a[c4]=(stock+(prev-stock)*blend[...,None])[c4]
    d5=(x>=1256)&(x<=1265)&(y>=265)&(y<=271)
    a[d5]=prev[d5]
    start=a.copy()
    low=gaussian_filter(start,(.82,.82,0))
    fine=np.clip(start-low,-14,14)
    used=np.zeros(x.shape,bool)
    footprints={}
    for name,(axis,knots,material,levels) in SURFACES.items():
        t=np.array(knots,dtype=float)
        across,along,origin=(x,y,876) if axis=='x' else (y,x,175)
        all_stations=np.arange(t[0,0],t[-1,0]+.01,.25)
        guides=PchipInterpolator(t[:,0],t[:,1:],axis=0)
        assert np.min(np.diff(guides(all_stations),axis=1))>=.8,name
        inside=(along>t[0,0])&(along<t[-1,0])
        for station in np.unique(along[inside]):
            ends=guides(station)
            # Replace the old interior contrast with two adjacent faces, joined
            # to actual neighboring values; keep the fine substrate variation.
            yy,xx=np.where((along==station)&(across>ends[0])&(across<ends[-1]))
            if not len(yy):continue
            u=across[yy,xx]
            if axis=='x': strip=low[station-175]
            else: strip=low[:,station-876]
            local=np.array([np.interp(ends-origin,np.arange(len(strip)),strip[:,ch]) for ch in range(3)]).T
            donor=local[0 if material=='first' else 3]
            colors=np.array([local[0],donor+levels[0],donor+levels[1],local[3]])
            profile=PchipInterpolator(ends,colors,axis=0)(u)
            taper=eased((station-t[0,0])/2.9)*eased((t[-1,0]-station)/2.9)
            edge=eased((u-ends[0])/1.4)*eased((ends[-1]-u)/1.4)
            assert not np.any(used[yy,xx]),name
            used[yy,xx]=True
            a[yy,xx]=start[yy,xx]+(profile+fine[yy,xx]-start[yy,xx])*(taper*edge)[:,None]
        footprints[name]=inside&(across>guides(np.clip(along,t[0,0],t[-1,0]))[...,0])&(across<guides(np.clip(along,t[0,0],t[-1,0]))[...,3])
    footprints['C4']|=c4
    footprints['D5']|=d5
    b=np.clip(np.rint(a),0,255).astype(np.uint8)
    changed=np.any(b!=stock,axis=2)
    assert np.max(np.sum(list(footprints.values()),axis=0))==1
    assert np.all(~changed|np.logical_or.reduce(list(footprints.values())))
    assert np.array_equal(b[(x>=1267)&(y>=265)&(y<=277)],stock[(x>=1267)&(y>=265)&(y<=277)])
    assert np.array_equal(b[d5],prev[d5])
    out=Path(out)
    for p in (out/'imagenes',out/'datos'):p.mkdir(parents=True,exist_ok=True)
    with (out/'datos'/'zonas_1005.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(('id','changed_pixels','x_min','y_min','x_max','y_max','components'))
        for name,owned in footprints.items():
            yy,xx=np.where(owned&changed)
            assert len(xx)>12,name
            w.writerow((name,len(xx),xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175,label(owned&changed,np.ones((3,3)))[1]))
    new=Image.fromarray(b)
    new.save(out/'imagenes'/'SUPERFICIES_1005_ESTUDIO.png',optimize=True)
    red=b.copy();red[changed]=np.rint(.3*b[changed]+.7*np.array([252,18,24])).astype(np.uint8)
    views=(reference,base,new,Image.fromarray(red),Image.blend(reference,new,.5))
    names=("Original","Control 999","Estudio 1005","Rojo vs 999","Overlay 50%")
    montage(views,[(0,0,434,259)]*5,names,3,(434,259),out/'imagenes'/'SUPERFICIES_1005_PIE.jpg')
    ims=[]; boxes=[]; groups=[]
    for name,m in footprints.items():
        yy,xx=np.where(m)
        u=(xx.min()+xx.max())//2;v=(yy.min()+yy.max())//2
        for im,n in zip(views,names):
            ims.append(im);boxes.append((u-20,v-20,u+20,v+20));groups.append(f'{name} {n}')
    montage(ims,boxes,groups,5,(120,120),out/'imagenes'/'SUPERFICIES_1005_RECORTES.jpg')

if __name__=='__main__':
    main(*sys.argv[1:])
