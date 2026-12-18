"""One ten-edit study, with D4 and other withheld regions unchanged."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,asim,lum,X
from lote_siluetas_1017 import sheet
from lote_reconstruccion_1019 import section as s

def build(base):
 o={}
 o['A1']=s(0,[1024,1027,1031,1035,1039,1043],[295,294,295,296,297,298],
 [-7,-4,-1,0,3,7,10,14],[[0]*8,[0,-6,-20,-26,-6,19,10,0],[0,-9,-24,-30,-7,31,9,0],
 [0,-5,-16,-23,-5,24,7,0],[0,-4,-9,-12,-3,14,5,0],[0]*8])
 o['A3']=s(1,[318,321,325,329,333,336],[1058,1059,1061,1062,1063,1065],
 [-7,-4,-2,0,2,4,6,12],[[0]*8,[0,3,0,-13,13,22,18,0],[0,2,0,-21,14,27,19,0],
 [0,5,-2,-18,11,26,32,0],[0,5,-2,-18,13,29,25,0],[0]*8])
 o['A5']=s(0,[1046,1049,1053,1057,1060],[386,386,386,387,388],[-6,-3,0,3,5,9,15],
 [[0]*7,[0,-6,-22,-17,-8,-4,0],[0,-9,-28,-18,-12,-5,0],[0,-8,-24,-19,-10,-4,0],[0]*7])
 o['B1']=s(0,[1108,1111,1113,1115,1118],[306,306,307,307,308],[-8,-5,-3,-1,0,3,6,10],
 [[0]*8,[0,9,22,8,-12,-10,-9,0],[0,8,21,5,-15,-11,-10,0],[0,8,18,7,-15,-12,-9,0],[0]*8])
 o['B2']=s(0,[1188,1192,1196,1200,1203],[306,306,310,311,312],[-8,-5,-3,0,2,5,8],
 [[0]*7,[0,0,-8,-19,-14,-5,0],[0,0,-8,-35,-24,-9,0],[0,0,-5,-20,-17,-7,0],[0]*7])
 o['B3']=s(0,[1140,1143,1147,1151,1155],[322,321,324,327,330],[-5,-2,0,2,5,8,12],
 [[0]*7,[0,5,0,-9,-17,-10,0],[0,9,0,-13,-25,-14,0],[0,6,0,-8,-17,-9,0],[0]*7])
 o['C2']=s(0,[1221,1225,1227,1229,1232],[245,245,245,245,246],[-5,-2,0,1,3,6],
 [[0]*6,[0,4,13,15,12,0],[0,7,16,19,14,0],[0,7,13,17,11,0],[0]*6])
 o['C3']=s(1,[246,250,253,256,258],[1234,1235,1235,1236,1236],[-6,-3,-1,0,2,4,7,11],
 [[0]*8,[0,0,-18,-32,7,9,-7,0],[0,0,-16,-24,5,13,-10,0],[0,0,-5,-10,3,7,-4,0],[0]*8])
 o['D1']=s(1,[248,251,254,256,258],[1273,1274,1274,1274,1274],[-5,-3,0,3,6,9,12],
 [[0]*7,[0,-6,-18,-10,-14,-8,0],[0,-7,-24,-15,-28,-12,0],[0,-4,-16,-10,-18,-8,0],[0]*7])
 o['D5']=s(1,[268,272,276,279],[1259]*4,[-12,-8,-4,0,3,6,9],
 [[0]*7,[0,6,12,19,13,7,0],[0,7,12,14,14,8,0],[0]*7])
 return o

KEY={
 'A1':[(1031,295),(1031,302),(1035,296)],
 'A3':[(1062,329),(1065,329),(1068,329)],
 'A5':[(1053,386),(1053,391),(1057,387)],
 'B1':[(1111,303),(1111,306),(1111,309)],
 'B2':[(1192,306),(1196,310),(1196,312)],
 'B3':[(1147,320),(1147,326),(1147,329)],
 'C2':[(1225,244),(1229,244),(1229,246)],
 'C3':[(1235,250),(1237,250),(1239,253)],
 'D1':[(1274,254),(1277,254),(1280,254)],
 'D5':[(1255,272),(1259,272),(1262,276)],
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
    for x,y in [(1031,315),(1073,371),(1147,324),(1268,272),(1274,258),(1257,358),(1288,294)]:
        assert not changed[y-175,x-876],(x,y)
    outpath.mkdir()
    asim(dst).save(outpath/'REMATES_1024_ESTUDIO.png',optimize=True)
    red=dst.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1024 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(outpath/'REMATES_1024_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    tones=[lum(v) for v in (ref,base,dst)]
    with (outpath/'remates_1024.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1024'])
        for (n,points),m in zip(KEY.items(),masks):
            yi,xi=np.where(m)
            boxes.append((n,max(876,871+int(xi.min())),max(175,170+int(yi.min())),min(1310,882+int(xi.max())),min(434,181+int(yi.max()))))
            for x,y in points:w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in tones]])
    sheet(outpath/'REMATES_1024_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':main()
