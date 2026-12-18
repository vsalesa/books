"""One study from 992. Reference samples guide profiles, never paint pixels."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from lote_planos_1015 import X,Y,registered,asim,lum
from lote_reconstruccion_1019 import section
from lote_empalmes_1020 import reshape
from lote_siluetas_1017 import sheet

def build(base):
    s=section
    out={}
    out['A2']=s(1,[263,266,270,276,281,284],[1041,1040,1041,1047,1049,1050],[-7,-4,0,3,7],
      [[0]*5,[0,-10,-20,-7,0],[0,-19,-34,-15,0],[0,-9,-16,-7,0],[0,-3,-5,-3,0],[0]*5])
    out['A3']=s(1,[362,365,371,375,379],[1067,1068,1069,1069,1068],[-17,-12,-6,0,4],
      [[0]*5,[0,16,10,-10,0],[0,22,12,-20,0],[0,13,9,-12,0],[0]*5])
    out['A5']=s(0,[1059,1063,1068,1073,1078,1082],[394,394,394,394,394,394],[-6,-2,0,3,6,11],
      [[0]*6,[0,-24,-46,-26,-6,0],[0,-16,-28,-8,14,0],[0,13,28,34,32,0],[0,8,17,20,19,0],[0]*6])
    out['B1']=s(0,[1120,1122,1125,1128,1131],[307,307,307,308,309],[-5,-2,0,2,4,7],
      [[0]*6,[0,10,19,10,-3,0],[0,17,37,18,-6,0],[0,11,19,10,-4,0],[0]*6])
    out['B2']=reshape(base,0,[1169,1172,1176,1180,1184,1188,1191],
      [[288,290,291,294,296,299,301]],[[288,290,293,295,297,299,301]],
      [[282,284,285,287,290,292,294],[296,299,301,302,304,306,309]],smooth=True)
    out['B3']=s(0,[1147,1153,1158,1163,1168,1173,1180],[332,335,336,336,336,336,340],[-4,-2,0,2,5,9],
      [[0]*6,[0,-8,-24,-31,-12,0],[0,-8,-20,-23,-10,0],[0,-5,-11,-13,-6,0],
       [0,0,2,3,3,0],[0,5,10,11,6,0],[0]*6])
    out['C3']=s(1,[226,229,233,238,244,249,252],[1234,1234,1235,1238,1241,1243,1244],[-6,-3,0,3,6,9,13],
      [[0]*7,[0,7,18,4,-10,-18,0],[0,17,50,12,-22,-38,0],
       [0,13,37,-9,-30,-24,0],[0,8,15,-26,-13,-6,0],[0,6,11,-8,-3,0,0],[0]*7])
    out['C4']=reshape(base,1,[209,214,220,225,229,233,235,240],
      [[1274,1270,1266,1268,1269,1271,1273,1278]],
      [[1274,1274,1273,1273,1274,1275,1275,1278]],
      [[1260,1259,1257,1258,1258,1260,1260,1267],
       [1287,1287,1286,1287,1287,1288,1288,1290]],smooth=True)
    out['D4']=s(0,[1229,1237,1242,1245,1251,1257,1264,1271,1281],
       [364,364,363,363,362,361,359,357,351],[-25,-21,-19,-16,-11,-5,-2,0,3,6,10,14],
       [[0]*12,[0,-3,-8,-4,0,0,-1,-3,-4,-1,0,0],[0,-8,-23,-10,0,0,-2,-9,-12,-5,-2,0],
        [0,-5,-16,-7,0,0,-3,-12,-21,-10,-4,0],[0,0,-2,0,0,0,-4,-14,-32,-18,-6,0],
        [0,0,0,0,0,0,-4,-18,-35,-25,-7,0],[0,0,0,0,0,0,-4,-14,-28,-17,-5,0],
        [0,0,0,0,0,0,-2,-9,-17,-9,-3,0],[0]*12])
    out['D5']=s(1,[281,286,290,294,297,299],[1257]*6,[-6,-3,0,2,4,8],
      [[0]*6,[0,8,21,15,4,0],[0,10,21,12,3,0],[0,8,17,8,0,0],[0,2,6,2,0,0],[0]*6])
    return out

KEY={
'A2':[(1041,270),(1047,276),(1053,264)],
'A3':[(1057,371),(1069,371),(1073,371)],
'A5':[(1063,394),(1073,394),(1073,400)],
'B1':[(1125,307),(1125,311),(1120,307)],
'B2':[(1176,295),(1180,295),(1184,297)],
'B3':[(1153,336),(1163,336),(1173,336)],
'C3':[(1235,233),(1244,233),(1241,244),(1244,244)],
'C4':[(1273,225),(1274,227),(1274,229),(1275,235)],
'D4':[(1242,342),(1245,343),(1257,364)],
'D5':[(1257,286),(1257,294),(1261,294)]}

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
    for x,y in [(1053,264),(1073,371),(1120,307),(1261,294),(1267,293),(1257,380),(1285,250)]:
        assert not changed[y-175,x-876],(x,y)
    outpath.mkdir()
    asim(dst).save(outpath/'CONTACTOS_1022_ESTUDIO.png',optimize=True)
    red=dst.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1022 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(outpath/'CONTACTOS_1022_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    tones=[lum(v) for v in (ref,base,dst)]
    with (outpath/'contactos_1022.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1022'])
        for (n,points),m in zip(KEY.items(),masks):
            yi,xi=np.where(m)
            boxes.append((n,max(876,871+int(xi.min())),max(175,170+int(yi.min())),min(1310,882+int(xi.max())),min(434,181+int(yi.max()))))
            for x,y in points:w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in tones]])
    sheet(outpath/'CONTACTOS_1022_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':main()
