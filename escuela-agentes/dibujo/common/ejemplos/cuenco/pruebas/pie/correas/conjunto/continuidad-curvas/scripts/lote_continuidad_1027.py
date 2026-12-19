"""One ten-edit study, with D4 and other withheld regions unchanged."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,asim,lum,X
from lote_siluetas_1017 import sheet
from lote_reconstruccion_1019 import section as s




from lote_planos_1015 import Y
from lote_perfiles_1025 import profile

def build(base):
 o={}
 o['A1']=profile(base,0,[1040,1044,1046,1048,1051],296,310,
 [[299,301,303,306,308],[300,302,304,306,308],[300,302,304,306,308]],
 [[129,124,159,168,196],[130,119,150,166,193],[146,128,165,182,204]])
 o['A3']=s(1,[363,367,370,373,376],[1075,1075,1076,1076,1077],[-8,-5,-3,-1,1,3,5,8],
 [[0]*8,[0,3,12,0,-15,-24,-17,0],[0,2,9,5,-12,-30,-24,0],[0,2,6,-3,-19,-25,-14,0],[0]*8])
 o['B1']=profile(base,0,[1118,1121,1124,1127,1130],302,323,
 [[307,309,313,316,319],[307,309,314,317,320],[308,310,315,317,321]],
 [[154,113,123,136,181],[169,120,125,137,189],[184,123,132,142,197]])
 o['B2']=profile(base,0,[1203,1207,1210,1213,1216],304,325,
 [[308,313,317,320,323],[309,313,316,319,322],[309,314,318,320,322]],
 [[169,156,111,146,153],[166,157,120,142,152],[159,148,116,130,148]])
 o['B3']=s(0,[1165,1168,1170,1173,1176],[351,351,351,351,350],[-6,-4,-1,0,2,4,7],
 [[0]*7,[0,-6,-26,-36,-23,-10,0],[0,-8,-31,-42,-26,-9,0],[0,-6,-24,-33,-20,-7,0],[0]*7])
 # A single broad, weak normal profile with common targets across the material
 # face; no start/end seam at x1144 or x1157 from the previous window.
 o['C1']=s(0,[1138,1144,1149,1154,1159,1164,1169],[204,206,208,210,212,214,216],
 [-7,-4,-2,0,2,4,7,10],[[0]*8,[0,2,5,-8,-13,-10,-3,0],
 [0,5,10,-10,-22,-17,-7,0],[0,6,11,-11,-23,-18,-7,0],
 [0,3,8,-9,-18,-13,-5,0],[0,1,3,-4,-7,-5,-2,0],[0]*8])
 o['C2']=s(0,[1213,1216,1219,1222,1225],[231,231,233,234,235],
 [-4,-2,-1,0,1,2,4,6],[[0]*8,[0,-2,9,21,12,-11,-25,0],
 [0,-1,7,18,-8,-13,-22,0],[0,0,3,10,-4,-9,-15,0],[0]*8])
 o['C3']=s(1,[219,221,222,224,225],[1238,1239,1240,1240,1240],
 [-5,-3,-1,0,1,3,5],[[0]*7,[0,-2,-5,-9,8,7,0],[0,-4,-8,-12,10,9,0],[0,-2,-6,-9,8,6,0],[0]*7])
 # Coupled face, dip and recovery. Position measured at each station; color
 # is still derived from 992. The contour of D4/D5 never enters this support.
 o['D1']=profile(base,1,[257,260,261,262,263,264,265,267,269],1278,1298,
 [[1282,1285,1287,1289,1293],[1282,1285,1287,1289,1293],[1283,1285,1287,1289,1294],
  [1283,1286,1288,1290,1294],[1286,1287,1288,1291,1295],[1287,1288,1290,1292,1295],[1288,1290,1291,1293,1295]],
 [[166,156,159,210,238],[187,164,151,203,235],[190,169,149,204,238],
  [185,176,154,199,237],[178,172,156,210,241],[182,158,174,225,243],[165,155,167,229,245]])
 o['D3']=s(1,[329,331,333,336,338],[1267,1267,1268,1269,1270],
 [-6,-4,-2,-1,0,1,3,5],[[0]*8,[0,3,12,19,17,-7,-10,0],
 [0,5,19,27,17,-13,-11,0],[0,3,13,22,12,-10,-9,0],[0]*8])
 return o

KEY={
 'A1':[(1044,303),(1046,305),(1048,305)],
 'A3':[(1074,367),(1078,370),(1076,373)],
 'B1':[(1121,316),(1124,308),(1127,309)],
 'B2':[(1207,309),(1207,319),(1213,319)],
 'B3':[(1168,351),(1171,350),(1173,353)],
 'C1':[(1147,208),(1150,210),(1156,209)],
 'C2':[(1216,231),(1219,233),(1219,237)],
 'C3':[(1239,222),(1241,222),(1241,224)],
 'D1':[(1283,262),(1287,262),(1289,262)],
 'D3':[(1267,333),(1269,333),(1269,336)],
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
    assert min((masks&changed).sum(axis=(1,2)))>=14
    # The former oversized heel rectangle contains the measured D3 interior
    # at y330–337. Exempt only this interior; keep all other heel pixels.
    contact=np.zeros_like(changed)
    contact[153:201,345:430]=True
    contact[155:163,384:400]=False  # y330–337/x1260–1275, D3 only
    assert not (changed & contact).any(), "D4 contact must remain unchanged"
    assert not changed[90:105,368:393].any(), "D5 must remain unchanged"
    for x,y in [(1050,288),(1115,346),(1115,357),(1192,303),(1260,272),(1257,358),(1294,295),(1270,321),(1277,212)]:
        assert not changed[y-175,x-876],(x,y)
    outpath.mkdir()
    asim(dst).save(outpath/'CONTINUIDAD_1027_ESTUDIO.png',optimize=True)
    red=dst.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1027 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(outpath/'CONTINUIDAD_1027_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    tones=[lum(v) for v in (ref,base,dst)]
    with (outpath/'continuidad_1027.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1027'])
        for (n,points),m in zip(KEY.items(),masks):
            yi,xi=np.where(m)
            boxes.append((n,max(876,871+int(xi.min())),max(175,170+int(yi.min())),min(1310,882+int(xi.max())),min(434,181+int(yi.max()))))
            for x,y in points:w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in tones]])
    sheet(outpath/'CONTINUIDAD_1027_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':main()
