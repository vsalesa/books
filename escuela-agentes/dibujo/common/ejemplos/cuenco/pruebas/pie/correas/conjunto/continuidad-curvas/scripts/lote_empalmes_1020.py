"""One 11-edit study from retained 992; shape built by monotone strip remapping."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.ndimage import map_coordinates, gaussian_filter
from lote_planos_1015 import X,Y,registered,asim,lum,ease
from lote_reconstruccion_1019 import section
from lote_siluetas_1017 import sheet

def curve(s,v,g):
    return PchipInterpolator(s,v)(np.clip(g,s[0],s[-1]))

def coords(axis, s, old, target, limits, smooth=False):
    """Inverse piecewise affine remap with stationary outer controls."""
    along,normal=(X,Y) if axis==0 else (Y,X)
    O=[curve(s,v,along) for v in old]
    T=[curve(s,v,along) for v in target]
    lo,hi=[curve(s,v,along) for v in limits]
    if smooth:
        fit=CubicSpline(s,np.array(target[0])-np.array(old[0]),bc_type='clamped')
        T=[O[0]+fit(np.clip(along,s[0],s[-1]))]
    us=[lo,*O,hi];vs=[lo,*T,hi]
    active=(along>s[0])&(along<s[-1])
    c=normal.copy()
    for a,b,u,v in zip(us,us[1:],vs,vs[1:]):
        assert np.all((b-a)[active]>0) and np.all((v-u)[active]>0)
        q=(normal>=u)&(normal<=v)&active
        c[q]=a[q]+(normal[q]-u[q])*(b[q]-a[q])/(v[q]-u[q])
    assert np.min(np.diff(c,axis=0 if axis==0 else 1))>0
    return (Y-175,c-876) if axis else (c-175,X-876)

def resample(base,c):
    return np.stack([map_coordinates(base[:,:,k],c,order=1) for k in range(3)],axis=-1)-base

def reshape(base,axis,s,old,target,limits,smooth=False):
    return resample(base,coords(axis,s,old,target,limits,smooth=smooth))

def build(base):
    out={}
    out['A1']=reshape(base,0,[985,988,1003,1014,1024,1034,1038,1042],
       [[301,302,301,301,302,304,305,306]],[[301,299,301,299,297,299,302,306]],
       [[292,292,292,292,292,293,296,297],[310,310,311,310,311,313,313,313]])
    out['A3']=section(1,[328,332,344,353,363,367],[1061,1062,1065,1066,1066,1067],
       [-13,-7,-3,1,5,9],[[0,0,0,0,0,0],[0,20,27,-19,16,0],[0,21,30,-21,17,0],
       [0,16,25,-20,18,0],[0,12,16,-14,12,0],[0,0,0,0,0,0]])
    out['A5']=reshape(base,0,[1061,1066,1072,1078,1084,1089],
       [[401,401,400,403,396,395]],[[401,402,402,401,398,395]],
       [[394,394,394,394,391,391],[407,408,408,409,406,405]])
    out['A5']+=section(0,[1062,1066,1072,1078,1084,1089],[402,402,401,401,398,397],
       [-4,-2,0,2,5],[[0,0,0,0,0],[0,12,6,-7,0],[0,13,9,-11,0],[0,9,2,-8,0],
        [0,11,3,-8,0],[0,0,0,0,0]])
    out['B1']=reshape(base,0,[1106,1110,1113,1118,1123,1128,1132],
       [[312,312,312,313,313,315,317]],[[312,312,313,314,316,318,317]],
       [[304,304,304,305,305,306,307],[319,319,320,322,324,326,327]])
    out['B4']=section(0,[1191,1195,1201,1207,1213,1218,1222],[350,350,348,347,347,346,346],
       [-4,-1,2,5,8,11],[[0,0,0,0,0,0],[0,0,17,8,0,0],
       [0,-5,24,16,-8,0],[0,-9,30,18,-13,0],[0,-6,32,25,-11,0],
       [0,-3,22,18,-7,0],[0,0,0,0,0,0]])
    out['C2']=reshape(base,0,[1214,1218,1222,1226,1230],
       [[245,246,245,242,242]],[[245,242,240,242,242]],
       [[236,236,237,237,237],[253,254,254,253,254]])
    out['C3']=section(1,[226,231,236,241,247,252,255],[1238,1238,1239,1241,1242,1240,1241],
       [-10,-6,-2,1,4,8],[[0,0,0,0,0,0],[0,19,30,-21,-9,0],
       [0,17,14,-13,-9,0],[0,11,24,-20,-9,0],[0,-15,22,-9,-9,0],
       [0,1,15,-9,-5,0],[0,0,0,0,0,0]])
    y=[177,182,188,194,201,211,219,225,230,240,250,260,271,283,294,302]
    old=np.array([1260,1267,1274,1279,1278,1273,1267,1268,1270,1275,1278,1285,1291,1294,1295,1294],float)-.5
    new=np.array([1260,1265,1273,1275,1276,1278,1276,1274,1276,1280,1285,1290,1293,1296,1295,1294],float)-.5
    e=reshape(base,1,y,[old],[new],[old-9,np.maximum(old,new)+8],smooth=True)
    out['C4']=np.where((Y<=230)[...,None],e,0)
    out['D1']=np.where((Y>230)[...,None],e,0)
    s=[1210,1218,1225,1231,1240,1250,1260,1270,1280,1290,1296,1302]
    oldTop=[347,347,344,342,340,338,335,331,326,320,317,315]
    oldExit=[360,357,354,352,348,345,342,337,333,326,323,320]
    top=[347,348,350,346,344,342,340,337,334,327,320,315]
    bottom=[360,365,368,365,363,361,361,357,353,347,335,320]
    out['D4']=reshape(base,0,s,[oldTop,oldExit],[top,bottom],
       [[341,342,339,337,334,331,329,325,321,312,309,308],
        [369,376,380,378,377,374,373,371,368,360,346,327]])
    # Ownership handoff: B4 retains upper contact, D4 handles the sole below.
    sole_upper=curve(s,top,X)
    b4Own=(Y<=sole_upper+2)&(X<1222)
    out['B4']=np.where(b4Own[...,None],out['B4'],0)
    out['D4']=np.where(b4Own[...,None],0,out['D4'])
    out['C2']*=ease((1230-X)/2)[...,None]
    out['C3']*=ease((X-1229)/2)[...,None]
    out['D5']=section(0,[1248,1254,1258,1262,1266],[276,276,278,278,277],
       [-11,-6,-1,5,10,16],[[0,0,0,0,0,0],[0,10,16,15,7,0],
       [0,13,21,19,11,0],[0,14,20,18,7,0],[0,0,0,0,0,0]])
    out["D5"] *= ease((X-1250)/3)[...,None]
    return out

def main():
    orig,base_path,dest=sys.argv[1:]
    dest=Path(dest)
    base=np.array(Image.open(base_path).convert('RGB'),float)
    assert base.shape==(*X.shape,3)
    ref=registered(orig)
    out=build(base)
    active=np.array([np.max(abs(v),axis=-1)>.55 for v in out.values()])
    assert len(out)==11
    assert active.sum(0).max()==1
    dst=np.asarray(asim(base+sum(out.values())),float)
    changed=np.any(dst!=base,axis=-1)
    assert np.all((changed[None,:,:]&active).sum(axis=(1,2))>20)
    for l,t,r,b in [(1300,206,1307,222),(1304,239,1309,255),(1242,267,1250,285),
                     (1256,301,1263,307),(1233,380,1270,388),(1043,287,1047,320)]:
        assert not changed[t-175:b-175,l-876:r-876].any(),(l,t,r,b)
    dest.mkdir(exist_ok=False)
    asim(dst).save(dest/'EMPALMES_1020_ESTUDIO.png',optimize=True)
    red=dst.copy();red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1020 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(dest/'EMPALMES_1020_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    for n,m in zip(out,active):
        yi,xi=np.where(m)
        boxes.append((n,max(876,871+int(xi.min())),max(175,170+int(yi.min())),
                      min(1310,882+int(xi.max())),min(434,181+int(yi.max()))))
    sheet(dest/'EMPALMES_1020_RECORTES.jpg',images,boxes,3,labels)
    key={'A1':[(1003,300),(1014,301),(1034,301)],'A3':[(1062,332),(1065,344),(1069,353)],
         'A5':[(1066,401),(1072,401),(1084,398)],'B1':[(1113,313),(1118,313),(1123,315)],
         'B4':[(1198,349),(1207,348),(1213,347)],'C2':[(1218,242),(1222,241),(1226,243)],
         'C3':[(1238,231),(1241,241),(1242,247)],'C4':[(1275,191),(1275,215),(1273,227)],
         'D1':[(1280,247),(1287,257),(1291,269)],'D4':[(1231,353),(1253,354),(1279,345)],
         'D5':[(1256,274),(1261,278),(1262,282)]}
    sm=[gaussian_filter(lum(v),1.2) for v in (ref,base,dst)]
    with (dest/'empalmes_1020.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1020'])
        for n,m in zip(out,active):
            for x,y in key[n]:w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in sm]])
    print('Changed pixels:',int(changed.sum()))
if __name__=='__main__':main()
