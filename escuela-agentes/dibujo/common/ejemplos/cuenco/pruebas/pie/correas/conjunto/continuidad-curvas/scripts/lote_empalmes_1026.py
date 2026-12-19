"""One ten-edit study, with D4 and other withheld regions unchanged."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,asim,lum,X
from lote_siluetas_1017 import sheet
from lote_reconstruccion_1019 import section as s



from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import Y,ease
from lote_perfiles_1025 import profile

def lower_a4(base):
    # Redistribute normal contrast symmetrically; position and colors are retained.
    l=lum(base)
    smooth=gaussian_filter1d(l,1.25,axis=1)
    qx=ease(np.clip((X-1110)/3,0,1))*ease(np.clip((1123-X)/3,0,1))
    qy=ease(np.clip((Y-347)/3,0,1))*ease(np.clip((356-Y)/4,0,1))
    d=np.clip((smooth-l)*.86,-29,29)*qx*qy
    return np.repeat(d[...,None],3,axis=-1)

def build(base):
 o={}
 o['A2']=s(0,[1056,1058,1061,1064,1067],[274]*5,[-6,-4,-1,0,2,4,7],
 [[0]*7,[0,-9,-18,-24,-15,-6,0],[0,-3,-9,-12,-7,-3,0],[0,-10,-15,-17,-17,-7,0],[0]*7])
 o['A4']=lower_a4(base)
 o['B1']=s(0,[1093,1096,1099,1102,1105],[303]*5,[-6,-4,-2,0,2,4,7,9],
 [[0]*8,[0,8,21,30,31,24,4,0],[0,9,24,40,36,23,4,0],[0,7,22,32,31,19,3,0],[0]*8])
 o['B2']=s(0,[1174,1177,1180,1183,1186],[309]*5,[-5,-3,-2,0,2,4,6],
 [[0]*7,[0,-5,-11,-19,-14,-6,0],[0,-7,-17,-27,-20,-7,0],[0,-7,-17,-30,-24,-8,0],[0]*7])
 o['B3']=s(0,[1155,1158,1161,1164,1167],[333,335,338,342,345],[-6,-3,-1,1,3,5,7],
 [[0]*7,[0,-8,-24,-31,-23,-10,0],[0,-9,-24,-32,-26,-10,0],[0,-5,-23,-36,-31,-14,0],[0]*7])
 o['C1']=profile(base,0,[1144,1147,1150,1153,1156,1158],199,220,
 [[204,206,209,213,216],[205,207,210,213,216],[205,207,210,213,217],[207,209,211,214,217]],
 [[156,112,112,152,170],[156,146,101,142,163],[151,140,109,138,169],[161,152,113,144,167]])
 o['C2']=s(0,[1174,1177,1180,1183,1186,1189,1192],[220,220,222,224,225,225,225],
 [-5,-3,-1,0,1,3,5,8],[[0]*8,[0,0,-12,-27,-34,-23,-10,0],[0,0,-10,-25,-33,-25,-11,0],[0,0,-9,-21,-29,-24,-10,0],[0,0,-13,-24,-31,-24,-9,0],[0,0,-8,-19,-24,-19,-7,0],[0]*8])
 o['D1']=s(1,[257,259,262,265,267],[1286,1286,1287,1288,1289],[-6,-4,-2,0,1,3,5,6],
 [[0]*8,[0,-3,-10,-32,-42,-23,-5,0],[0,-4,-14,-48,-43,-25,-8,0],[0,-4,-13,-39,-44,-31,-9,0],[0]*8])
 o['D2']=s(1,[290,293,295,297,300],[1287]*5,[-3,-2,0,1,2,3,5],
 [[0]*7,[0,10,19,4,-15,-11,0],[0,10,17,0,-17,-10,0],[0,4,11,-7,-16,-8,0],[0]*7])
 o['D3']=s(1,[301,303,306,309,312],[1276]*5,[-5,-4,-2,0,1,2,3,4,6],
 [[0]*9,[0,-2,-10,-15,-25,-38,-36,-17,0],[0,-8,-11,-18,-33,-44,-28,-14,0],[0,-4,-9,-10,-24,-19,-9,-3,0],[0]*9])
 return o

KEY={
 'A2':[(1058,274),(1061,274),(1064,275)],
 'A4':[(1115,350),(1116,350),(1116,352)],
 'B1':[(1099,302),(1099,303),(1102,304)],
 'B2':[(1180,308),(1183,309),(1183,311)],
 'B3':[(1158,335),(1161,339),(1164,345)],
 'C1':[(1147,208),(1150,210),(1156,209)],
 'C2':[(1177,220),(1183,224),(1186,225)],
 'D1':[(1286,259),(1287,262),(1289,265)],
 'D2':[(1287,293),(1288,295),(1289,297)],
 'D3':[(1278,303),(1278,306),(1277,309)],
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
    for x,y in [(1095,314),(1115,346),(1115,357),(1192,303),(1268,272),(1257,358),(1294,295),(1270,321),(1277,212)]:
        assert not changed[y-175,x-876],(x,y)
    outpath.mkdir()
    asim(dst).save(outpath/'EMPALMES_1026_ESTUDIO.png',optimize=True)
    red=dst.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1026 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(outpath/'EMPALMES_1026_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    tones=[lum(v) for v in (ref,base,dst)]
    with (outpath/'empalmes_1026.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1026'])
        for (n,points),m in zip(KEY.items(),masks):
            yi,xi=np.where(m)
            boxes.append((n,max(876,871+int(xi.min())),max(175,170+int(yi.min())),min(1310,882+int(xi.max())),min(434,181+int(yi.max()))))
            for x,y in points:w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in tones]])
    sheet(outpath/'EMPALMES_1026_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':main()
