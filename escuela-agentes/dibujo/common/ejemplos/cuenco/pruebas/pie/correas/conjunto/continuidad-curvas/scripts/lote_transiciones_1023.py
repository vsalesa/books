"""One ten-edit study. Independent masks; reference used only in QA."""
import numpy as np
from scipy.ndimage import gaussian_filter
import csv,sys
from pathlib import Path
from PIL import Image
from lote_planos_1015 import registered,asim
from lote_siluetas_1017 import sheet
from lote_planos_1015 import X,Y,lum
from lote_reconstruccion_1019 import section as s, bounded_curve

def d4(base):
    # One continuous facing-to-cloth cross-section, not a second painted sole.
    # Station limits anchor to existing luma; internal targets guide the surface
    # and keep grain from the retained study rather than the original.
    xs=[1234,1242,1249,1257,1264,1271,1279]
    top=[339,340,338,337,335,333,328]
    drop=[348,346,344,342,340,338,334]
    trough=[361,359,358,358,355,353,349]
    exit_=[366,365,364,364,361,359,355]
    end=[376,376,375,374,371,369,367]
    smooth=gaussian_filter(lum(base),.95)
    def sample(x,y):
        return smooth[y-175,x-876]
    levels=[]
    for i,x in enumerate(xs):
        a,b,c,d,e=[v[i] for v in (top,drop,trough,exit_,end)]
        mid=[145,130,127,136,135,138,150][i]
        valley=[115,116,112,105,107,112,133][i]
        yy=np.arange(175,434)
        # Interpolate luminance itself inside the shape, rather than preserve an
        # old incompatible ridge by interpolating sparse offsets only.
        target=bounded_curve([a,b,c,d,e],[sample(x,a),mid,valley,173,sample(x,e)],yy)
        ridge=smooth[:,x-876]
        strength=np.interp(yy,[a,a+3,e-4,e],[0,1,1,0])
        delta=(target-ridge)*strength
        if i in (0,len(xs)-1):delta[:]=0
        levels.append(delta)
    profile=bounded_curve(xs,np.stack(levels),X[0])
    # Vector-valued interpolation returns [x,y]; all deltas outside anchors are zero.
    delta=profile.T
    return np.repeat(delta[...,None],3,axis=-1)

def build(base):
    o={}
    o['A1']=s(0,[989,993,997,1001,1006,1012],[295,295,295,295,295,297],
      [-7,-4,-1,0,3,7],[[0]*6,[0,-6,-17,-24,-10,0],[0,-9,-18,-30,-12,0],[0,-11,-24,-37,-16,0],[0,-8,-21,-32,-17,0],[0]*6])
    o['A3']=s(1,[341,345,349,354,359,362],[1068,1069,1070,1070,1071,1072],
      [-7,-4,-2,0,3,7],[[0]*6,[0,-8,-17,13,16,0],[0,-6,-18,14,17,0],
       [0,-5,-11,15,19,0],[0,-8,-18,15,16,0],[0]*6])
    o['A4']=s(1,[344,348,352,356],[1115,1116,1116,1116],
      [-5,-3,-1,1,3,6],[[0]*6,[0,3,16,-14,-8,0],[0,4,19,-18,-7,0],[0]*6])
    o['A5']=s(0,[1079,1082,1085,1089,1093,1096],[392,392,390,391,389,389],
      [-9,-5,-2,0,3,7],[[0]*6,[0,-15,-24,14,23,0],[0,-19,-25,19,24,0],
       [0,-14,-11,14,18,0],[0,-9,-20,12,16,0],[0]*6])
    o['C1']=s(0,[1169,1172,1176,1180,1184,1188],[218,218,219,220,222,224],
      [-6,-4,-2,0,2,6],[[0]*6,[0,3,5,-8,-4,0],[0,3,7,-13,-5,0],
       [0,2,6,-17,-9,0],[0,3,4,-3,-9,0],[0]*6])
    o['C2']=s(0,[1194,1197,1202,1207,1212,1216],[226,227,230,232,234,236],
      [-8,-5,-3,-1,0,2,7],[[0]*7,[0,3,8,7,9,3,0],[0,6,9,1,-7,-4,0],
       [0,8,15,5,-9,-7,0],[0,8,13,-2,-12,-8,0],[0]*7])
    o['C4']=s(1,[225,229,232,235,239],[1260,1262,1263,1261,1260],
      [-4,-2,0,2,5,8,11,15,18,21],
      [[0]*10,[0,3,-19,-11,7,9,-12,-9,-6,0],[0,3,-26,-20,7,10,-16,-11,-7,0],
       [0,1,-24,-11,8,10,-13,-8,-7,0],[0]*10])
    o['D2']=s(1,[287,290,294,298],[1295,1295,1295,1294],
      [-4,-2,-1,1,3,5],[[0]*6,[0,4,10,-10,-6,0],[0,3,9,-9,-5,0],[0]*6])
    o['D3']=s(1,[298,302,306,310,313],[1278,1278,1277,1277,1276],
      [-6,-3,-1,0,2,5,8],[[0]*7,[0,2,-13,-27,8,10,0],[0,4,-10,-21,6,8,0],
       [0,5,-8,-16,8,10,0],[0]*7])
    o['D4']=d4(base)
    return o

KEY={'A1':[(993,295),(1001,295),(1006,295)],'A3':[(1068,345),(1070,354),(1071,359)],
     'A4':[(1115,348),(1117,348),(1117,352)],'A5':[(1082,388),(1085,390),(1089,391)],
     'C1':[(1176,219),(1180,220),(1184,222)],'C2':[(1202,230),(1207,228),(1207,232)],
     'C4':[(1262,229),(1263,232),(1276,232),(1261,235)],'D2':[(1294,290),(1296,290),(1296,294)],
     'D3':[(1278,302),(1277,306),(1277,310)],'D4':[(1242,349),(1257,358),(1257,364),(1264,356)]}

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
    for x,y in [(1001,280),(1073,371),(1120,307),(1261,294),(1288,294),(1257,380),(1285,250)]:
        assert not changed[y-175,x-876],(x,y)
    outpath.mkdir()
    asim(dst).save(outpath/'TRANSICIONES_1023_ESTUDIO.png',optimize=True)
    red=dst.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1023 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(outpath/'TRANSICIONES_1023_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    tones=[lum(v) for v in (ref,base,dst)]
    with (outpath/'transiciones_1023.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1023'])
        for (n,points),m in zip(KEY.items(),masks):
            yi,xi=np.where(m)
            boxes.append((n,max(876,871+int(xi.min())),max(175,170+int(yi.min())),min(1310,882+int(xi.max())),min(434,181+int(yi.max()))))
            for x,y in points:w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in tones]])
    sheet(outpath/'TRANSICIONES_1023_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':main()
