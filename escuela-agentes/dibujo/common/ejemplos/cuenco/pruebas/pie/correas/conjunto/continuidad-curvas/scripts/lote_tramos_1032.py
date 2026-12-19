"""One ten-edit trial. The registered original is for comparison only."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import X,Y,registered,lum,asim,ease
from lote_siluetas_1017 import sheet
from lote_uniones_1031 import bells,restore
from lote_planos_1030 import gates

FIELDS={
'A3':(1,[317,320,323,326,329],[
 ([1059,1059,1059.5,1060.5,1060.5],[0,-19,-22,-21,0],2.7),
 ([1062,1062.5,1064,1064.7,1065],[0,20,19,23,0],3.2)]),
'B1':(0,[1147,1149,1151,1153,1155,1157],[
 ([322,323,324.5,325.5,326.5,327],[0,-17,-25,-22,-11,0],4.7),
 ([331,332,332,332,332,332],[0,8,11,8,5,0],2.8)]),
'B2':(0,[1206,1208,1210,1212,1214,1216,1217],[
 ([314,318,316,318,320,324,324],[0,-16,-12,-15,-13,-10,0],3.2),
 ([320,320,321.5,322,323,325,325],[0,5,9,10,8,7,0],2.7)]),
'C1':(0,[1170,1172,1175,1178,1181,1184,1187,1190],[
 ([218,218.5,219,220,221,222.5,224,225],[0,-11,-16,-24,-20,-24,-15,0],3.9),
 ([221,221,222,223,225,225.5,227,228],[0,6,6,7,7,7,4,0],2.6)]),
'C2':(1,[233,235,237,239,241,243,246],[
 ([1227,1227,1228,1228,1227,1227,1228],[0,-5,-11,-8,0,9,0],3.5),
 ([1231,1231,1231,1231,1230,1230,1230],[0,8,18,15,12,8,0],2.9)]),
'C4':(1,[186,189,192,195,198,201],[
 ([1260,1261,1261.8,1261.6,1261.2,1261],[0,12,17,14,9,0],3.2),
 ([1264,1264.6,1264.8,1264.7,1264.5,1264],[0,-14,-21,-19,-11,0],2.8)]),
'D1':(1,[241,243,244,246,248,250],[
 ([1268,1268.5,1269.5,1270,1270.5,1271],[0,-13,-19,-15,-9,0],2.9)]),
'D3':(1,[280,283,286,289,292],[
 ([1271,1271.6,1272.5,1273.7,1274],[0,5,8,6,0],2.8),
 ([1276,1276,1276.6,1277.3,1278],[0,-16,-23,-24,0],3.5)]),
'D4':(0,[1230,1234,1238,1242,1246,1250],[
 ([335,334,332,332,330,330],[0,-10,-15,-16,-14,0],4.7),
 ([339,338,337,337,335,334],[0,19,24,30,24,0],5.4),
 ([347,347,346,346,345,344],[0,-12,-17,-22,-18,0],4.2)])
}

def joins(path,im):
    with path.open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['zone','source','station','sigma','window','min_at','min','max_at','max','cross180'])
        for name,img in im.items():
            a=lum(img)
            for zone,stations,lo,hi,windows in [
              ('A4',[341,344,347,349,350,351],1106,1127,[(1118,1124)]),
              ('C2',[235,237,239,241,243],1212,1235,[(1223,1231)]),
              ('D4',[1234,1238,1242,1246],326,351,[(329,338),(339,347),(347,350)])]:
                a1=np.arange(lo,hi)+.5
                for k in stations:
                    row=a[lo-175:hi+1-175,k-876] if zone=='D4' else a[k-175,lo-876:hi+1-876]
                    for s in [.6,1.,1.4]:
                        b=gaussian_filter1d(row,s)
                        d=np.diff(b)
                        for l,r in windows:
                            ids=np.flatnonzero((a1>=l)&(a1<=r))
                            i,j=ids[d[ids].argmin()],ids[d[ids].argmax()]
                            crosses=[round(lo+t+float((180-b[t])/d[t]),3) for t in ids if b[t]<180<=b[t+1]]
                            w.writerow([zone,name,k,s,f'{l}:{r}',a1[i],round(d[i],2),a1[j],round(d[j],2),' '.join(map(str,crosses))])

def main(original,retained,out):
    base=np.array(Image.open(retained).convert('RGB'),float)
    assert base.shape==(*X.shape,3)
    # A4: keep old-edge residual removal but taper the stop of the face earlier.
    a4=restore(base)['A4']*ease((351-Y)/5)
    a4+=bells(1,[341,343,344,345,347],[
          ([1119,1119,1119,1119,1119],[0,-4,-8,-6,0],2.1),
          ([1122,1122,1122,1122,1122],[0,4,8,5,0],2.2)])
    d={'A4':a4,**{k:bells(*v) for k,v in FIELDS.items()}}
    for k,mask in {
       'A3':X<=1054,'B1':Y>=334,'B2':(X<=1206)|(X>=1217)|(Y>=326),
       'C1':X<=1170,'C2':X>=1230,'C4':X>=1267,'D1':X>=1273,'D3':X>=1278,'D4':Y>=350}.items():
        d[k][mask]=0
    # Roll off against protected boundaries to avoid a new seam.
    for k,t in {'B2':ease((326-Y)/2), 'C2':ease((1230-X)/2),
                'C4':ease((1267-X)/2),'D1':ease((1273-X)/2),
                'D3':ease((1278-X)/2),'D4':ease((350-Y)/2)}.items():
        d[k]*=t
    assert len(d)==10
    masks=np.stack([abs(v)>.49 for v in d.values()])
    assert masks.sum(axis=0).max()==1
    picture=np.clip(np.rint(base+sum(d.values())[...,None]),0,255)
    changed=(picture!=base).any(axis=2)
    guard=((X>=1267)&(Y>=186)&(Y<=201))|((X>=1230)&(Y>=233)&(Y<=246)&(X<1255))|((X>=1278)&(Y>=280)&(Y<=292))
    assert not changed[guard].any()
    ref=registered(original)
    red=picture.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,picture,red,(ref+picture)*.5]
    labels=['ORIGINAL','992 RETENIDA','1032 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    out=Path(out);out.mkdir()
    asim(picture).save(out/'TRAMOS_1032_ESTUDIO.png',optimize=True)
    boxes=[]
    with (out/'huellas_1032.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','pixels'])
        for key,m in sorted(zip(d,masks)):
            jj,ii=np.where(m);assert jj.size
            w.writerow([key,int((changed&m).sum())])
            boxes.append((key,int(ii.min())+871,int(jj.min())+170,
                              min(1310,int(ii.max())+882),min(434,int(jj.max())+181)))
    sheet(out/'TRAMOS_1032_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(out/'TRAMOS_1032_RECORTES.jpg',images,boxes,3,labels)
    joins(out/'uniones_1032.csv',dict(original=ref,retained=base,study=picture))
    print(int(changed.sum()))
if __name__=='__main__':main(*sys.argv[1:])
