"""One ten-edit study, with D4 and other withheld regions unchanged."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,asim,lum,X
from lote_siluetas_1017 import sheet
from lote_reconstruccion_1019 import section as s


from scipy.ndimage import gaussian_filter, map_coordinates
from lote_planos_1015 import Y
from lote_reconstruccion_1019 import bounded_curve

def profile(base,axis,stations,lo,hi,knots,levels):
    # Replace the whole tonal profile between unchanged endpoints. The retained
    # fine grain and chroma survive; the registered original is QA-only.
    a,b=(X,Y) if axis==0 else (Y,X)
    v=gaussian_filter(lum(base),.57)
    normals=np.arange(lo,hi+1)
    profiles=[]
    for i,station in enumerate(stations):
        j=station-int(a.min())
        old=v[lo-175:hi+1-175,j] if axis==0 else v[j,lo-876:hi+1-876]
        if i in (0,len(stations)-1):
            profiles.append(np.zeros(len(normals)))
            continue
        target=bounded_curve([lo,*knots[i-1],hi],[old[0],*levels[i-1],old[-1]],normals)
        profiles.append(target-old)
    vals=bounded_curve(stations,np.asarray(profiles),a[0] if axis==0 else a[:,0])
    d=np.zeros_like(a)
    if axis==0: d[lo-175:hi+1-175,:]=vals.T
    else: d[:,lo-876:hi+1-876]=vals
    return np.repeat(d[...,None],3,axis=-1)

def build(base):
 o={}
 o['A1']=profile(base,0,[1028,1031,1033,1035,1039],292,310,
 [[295,298,301,305,308],[295,298,302,306,308],[296,299,302,306,308]],
 [[120,168,194,214,224],[124,170,196,216,225],[128,172,196,215,225]])
 o['A2']=s(0,[1045,1049,1052,1054,1057],[282,282,282,282,282],
 [-5,-2,0,2,4,6],[[0]*6,[0,-6,-19,-25,-7,0],[0,-5,-16,-20,-6,0],[0,-3,-9,-11,0,0],[0]*6])
 o['A3']=profile(base,1,[324,329,331,333,337],1050,1073,
 [[1054,1058,1062,1066,1070],[1054,1058,1062,1066,1070],[1055,1059,1063,1067,1071]],
 [[172,164,108,159,144],[176,162,109,166,146],[171,158,112,159,141]])
 o['A4']=profile(base,1,[329,332,335,339,344],1106,1121,
 [[1109,1113,1116,1119],[1109,1114,1116,1119],[1111,1114,1116,1119]],
 [[137,149,175,195],[138,160,183,202],[135,159,185,208]])
 o['B2']=s(0,[1188,1192,1196,1200,1203],[310,310,310,311,312],
 [-3,-2,0,2,5,8],[[0]*6,[0,0,-13,-13,-4,0],[0,-27,-51,-46,-15,0],[0,-13,-28,-23,-10,0],[0]*6])
 o['B4']=s(0,[1196,1198,1200,1202,1205],[350]*5,[-4,-2,-1,0,1,3,6],
 [[0]*7,[0,11,30,37,42,6,0],[0,20,36,49,53,10,0],[0,10,25,36,39,7,0],[0]*7])
 o['C1']=profile(base,0,[1158,1160,1164,1168,1170],206,221,
 [[209,212,214,218],[209,212,214,218],[209,212,214,218]],
 [[128,138,111,163],[138,144,114,155],[133,138,115,153]])
 # Normal displacement blends to zero away from the mapped outer transition.
 d=bounded_curve([197,200,204,208,212,215,218],[0,0,-1,3.8,5.6,2.4,0],Y)
 d*=np.clip((X-1268)/4,0,1)*np.clip((1293-X)/8,0,1)
 coords=np.stack([Y-175,X-876-d])
 o['C4']=np.stack([map_coordinates(base[:,:,i],coords,order=1,mode='nearest') for i in range(3)],axis=-1)-base
 o['D2']=s(1,[302,305,309,313,316],[1294,1293,1291,1289,1288],
 [-6,-3,-2,-1,0,2,4,7],[[0]*8,[0,3,11,20,-7,-4,-1,0],
 [0,5,15,23,-4,-5,-2,0],[0,3,12,17,-4,-4,-1,0],[0]*8])
 o['D3']=s(1,[315,318,321,324,327],[1269,1269,1270,1271,1271],
 [-6,-4,-2,-1,0,2,4,6,9],[[0]*9,[0,-4,-15,-24,-26,-14,9,10,0],
 [0,-5,-19,-35,-42,-23,14,19,0],[0,-3,-11,-22,-29,-14,8,11,0],[0]*9])
 return o

KEY={
 'A1':[(1032,298),(1032,304),(1032,305)],
 'A2':[(1049,282),(1049,283),(1052,284)],
 'A3':[(1055,331),(1062,331),(1066,331)],
 'A4':[(1110,335),(1114,335),(1116,339)],
 'B2':[(1192,303),(1196,309),(1196,312)],
 'B4':[(1198,350),(1200,351),(1202,351)],
 'C1':[(1164,212),(1164,214),(1164,218)],
 'C4':[(1275,208),(1275,212),(1281,212)],
 'D2':[(1289,309),(1290,309),(1291,309)],
 'D3':[(1269,321),(1270,321),(1274,321)]
}

def main():
    original,basepath,dest=sys.argv[1:]
    outpath=Path(dest)
    base=np.array(Image.open(basepath).convert('RGB'),float)
    assert base.shape==(*X.shape,3)
    ref=registered(original)
    stages=build(base)
    assert list(stages)==list(KEY)
    masks=np.array([np.max(abs(v),axis=-1)>.55 for v in stages.values()])
    assert masks.sum(axis=0).max()==1
    dst=np.asarray(asim(base+sum(stages.values())),float)
    changed=(dst!=base).any(axis=-1)
    assert min((masks&changed).sum(axis=(1,2)))>20
    assert not changed[153:201,345:430].any(), "D4 must remain unchanged"
    for x,y in [(1031,315),(1073,371),(1147,324),(1268,272),(1274,258),(1257,358),(1288,294),(1192,303),(1054,286)]:
        assert not changed[y-175,x-876],(x,y)
    outpath.mkdir()
    asim(dst).save(outpath/'PERFILES_1025_ESTUDIO.png',optimize=True)
    red=dst.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1025 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(outpath/'PERFILES_1025_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    tones=[lum(v) for v in (ref,base,dst)]
    with (outpath/'perfiles_1025.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1025'])
        for (n,points),m in zip(KEY.items(),masks):
            yi,xi=np.where(m)
            boxes.append((n,max(876,871+int(xi.min())),max(175,170+int(yi.min())),min(1310,882+int(xi.max())),min(434,181+int(yi.max()))))
            for x,y in points:w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in tones]])
    sheet(outpath/'PERFILES_1025_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':main()
