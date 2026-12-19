"""One ten-edit trial. Source pixels are read only for the comparison."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter,map_coordinates
from lote_planos_1015 import X,Y,registered,lum,asim,ease
from lote_siluetas_1017 import sheet
from lote_planos_1030 import boundaries,gates

# Stations and measured trajectories. Each bell is a compact, tapered
# material transition, with no rectangular repaint and no copied reference.
FIELDS={
'A2':(1,[297,299,302,304,306,308],[
 ([1102,1102,1105.8,1106.4,1107.6,1108.0],[0,9,16,15,7,0],2.8),
 ([1106,1106,1109.2,1109.8,1110.4,1111.0],[0,-9,-19,-16,-7,0],3.2)]),
'A5':(1,[361,364,366,368,370,372,374,378],[
 ([1138,1136,1137,1134,1130,1129,1128,1128],[0,-15,-24,-27,-25,-14,-8,0],7),
 ([1143,1143,1143,1141,1138,1134,1134,1138],[0,8,11,14,15,16,10,0],6.5)]),
'B3':(0,[1168,1170,1173,1175,1177,1179,1183],[
 ([363,362,363,362,361,360,360],[0,12,17,15,11,8,0],3.4),
 ([371,370,369,367,366,365,364],[0,-10,-20,-23,-19,-14,0],3.6)]),
'B4':(0,[1208,1211,1212,1214,1216,1218],[
 ([347,348,348,347,348,348],[0,19,24,22,12,0],3.8),
 ([354,354,354,353,356,356],[0,-11,-16,-19,-19,0],3.1)]),
'C2':(0,[1216,1218,1220,1222,1224,1227,1230],[
 ([239,238,238.5,238.7,239,239,240],[0,-6,-13,-20,-25,-12,0],3.4),
 ([243,244,242,242,243,244,244],[0,4,8,10,13,7,0],2.8)]),
'C4':(1,[233,234,235,237,239,241],[
 ([1261,1261,1260.8,1259.9,1259,1259],[0,-13,-23,-27,-13,0],2.5),
 ([1264,1264,1263.7,1263.6,1263,1263],[0,3,6,14,8,0],2.2)]),
'D2':(1,[312,314,316,318,320,322],[
 ([1282,1282,1281,1280,1279,1278],[0,-19,-18,-17,-15,0],2.3),
 ([1287,1287,1287,1285.2,1284.5,1284],[0,12,20,19,17,0],2.8)])
}

def interp(ks,vs,grid):
    return PchipInterpolator(ks,vs)(np.clip(grid,ks[0],ks[-1]))

def bells(axis,ks,sets):
    along,cross=(X,Y) if axis==0 else (Y,X)
    ans=np.zeros_like(X)
    for centers,amplitudes,width in sets:
        n=(cross-interp(ks,centers,along))/width
        ans+=np.maximum(0,1-n*n)**2*interp(ks,amplitudes,along)
    return ans

def donor(residual,box,t,n):
    x0,x1,y0,y1=box
    patch=residual[y0-175:y1-175,x0-876:x1-876]
    u=t*(x1-x0-1)
    v=n*(y1-y0-1)
    q=map_coordinates(patch,(v,u),order=1,mode='nearest')
    return q-np.median(patch)

def restore(base):
    a=lum(base)
    low=gaussian_filter(a,.8)
    residual=a-low
    d=boundaries(low)
    spec={
       'A1':(Y,X,[1012,1019,1022,1028,1034,1040],[302,302,303,304,305,306],298.5,
             (1029,1038,278,283),(1033,1042,311,316)),
       'A4':(X,Y,[333,339,342,345,347,352],[1111,1112,1114,1115,1116,1119],1120.0,
             (1101,1108,337,347),(1126,1131,340,347))
    }
    for k,(cross,along,ks,old,target,leather,skin) in spec.items():
        path=interp(ks,old,along)
        along_mix=ease((along-ks[0])/5)*ease((ks[-1]-along)/5)
        mask=along_mix*ease((5.2-abs(cross-path))/2.3)
        f=np.clip((along-ks[0])/(ks[-1]-ks[0]),0,1)
        n=np.clip((cross-path+5.2)/10.4,0,1)
        t=ease((cross-target+1.5)/3)
        grain=donor(residual,leather,f,n)*(1-t)+donor(residual,skin,f,n)*t
        d[k]+=mask*(grain-residual)
    return d

def main(original,retained,out):
    base=np.array(Image.open(retained).convert('RGB'),float)
    assert base.shape==(*X.shape,3)
    d=restore(base)
    for k,sp in FIELDS.items():d[k]=bells(*sp)
    d['A5']*=ease((X-1123)/3)
    d['C4'][X>=1267]=0
    d['D2'][X>=1288]=0
    # Shade loss falls off before the retained Achilles shadow starts.
    t=ease((X-1250)/6)*ease((1264-X)/7)
    amp=interp([254,257,260,264,267,270],[0,5,14,18,8,0],Y)
    d['D5']=t*amp
    assert len(d)==10
    masks=np.stack([abs(v)>.49 for v in d.values()])
    assert masks.sum(axis=0).max()==1
    picture=np.clip(np.rint(base+sum(d.values())[...,None]),0,255)
    changed=(picture!=base).any(axis=2)
    guard=((X>=1264)&(Y>=255)&(Y<=276))|((X>=1267)&(Y>=233)&(Y<=241))|((X>=1288)&(Y>=312)&(Y<=322))|((X<=1123)&(Y>=353)&(Y<=386))
    assert not changed[guard].any()
    ref=registered(original)
    red=picture.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,picture,red,(ref+picture)*.5]
    labels=['ORIGINAL','992 RETENIDA','1031 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    out=Path(out);out.mkdir()
    asim(picture).save(out/'UNIONES_1031_ESTUDIO.png',optimize=True)
    boxes=[]
    with (out/'huellas_1031.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','pixels'])
        for key,m in sorted(zip(d,masks)):
            jj,ii=np.where(m)
            assert jj.size
            w.writerow([key,int((changed&m).sum())])
            boxes.append((key,int(ii.min())+871,int(jj.min())+170,
                              min(1310,int(ii.max())+882),min(434,int(jj.max())+181)))
    sheet(out/'UNIONES_1031_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(out/'UNIONES_1031_RECORTES.jpg',images,boxes,3,labels)
    gates(out/'bordes_1031.csv',dict(original=ref,retained=base,study=picture))
    print(int(changed.sum()))
if __name__=='__main__':main(*sys.argv[1:])
