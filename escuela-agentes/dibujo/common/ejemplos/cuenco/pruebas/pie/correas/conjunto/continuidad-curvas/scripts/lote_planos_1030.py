"""One ten-edit trial. Registered original is used only for validation."""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from lote_planos_1015 import X,Y,registered,lum,asim,ease
from lote_siluetas_1017 import sheet

# Tangential station, normal bounds, and explicitly reconstructed low-frequency profile.
# The opening and closing points are sampled from the retained image itself.
P={
'A2':(0,[1100,1104,1107,1114,1122,1131,1134],(293,311),[
 [(295,132),(297,165),(300,161),(304,118),(308,149)],
 [(299,120),(302,133),(304,166),(307,113),(309,130)],
 [(298,133),(302,159),(304,166),(307,119),(309,142)],
 [(296,134),(301,158),(305,110),(308,150)],
 [(294,133),(296,118),(298,139),(302,157),(307,132)]]),
'A5':(0,[1127,1130,1133,1136,1139,1142,1145],(362,388),[
 [(369,104),(373,154),(377,155),(381,159),(384,111)],
 [(367,100),(370,119),(373,154),(378,160),(381,150),(384,97)],
 [(366,96),(369,116),(372,149),(377,159),(379,142),(382,106)],
 [(365,101),(368,114),(371,147),(375,153),(380,105)],
 [(365,114),(368,132),(371,150),(375,152),(379,109)]]),
'B3':(0,[1167,1170,1173,1176,1182,1185],(351,374),[
 [(355,87),(357,108),(359,148),(364,158),(368,144),(371,101)],
 [(355,84),(357,105),(359,155),(364,176),(366,158),(369,92)],
 [(354,102),(356,115),(359,155),(363,164),(366,116),(370,111)],
 [(354,105),(356,136),(360,169),(362,155),(365,119),(370,112)]]),
'B4':(0,[1208,1210,1212,1214,1216,1218],(341,357),[
 [(344,107),(346,104),(348,152),(351,159),(354,112)],
 [(344,106),(346,101),(348,152),(351,160),(354,106)],
 [(344,109),(346,106),(348,150),(351,156),(354,108)],
 [(344,112),(346,116),(348,145),(351,145),(354,109)]]),
'C2':(0,[1215,1218,1221,1224,1227,1230],(229,246),[
 [(232,136),(234,139),(236,103),(239,110),(243,143)],
 [(231,141),(234,136),(236,106),(240,123),(243,135)],
 [(232,135),(235,133),(237,104),(241,126),(244,143)],
 [(232,133),(235,131),(237,105),(240,123),(244,146)]]),
'C4':(1,[227,229,230,232,233,236],(1256,1267),[
 [(1259,151),(1260,147),(1262,106),(1264,140)],
 [(1259,151),(1260,147),(1262,98),(1264,142)],
 [(1259,135),(1260,130),(1262,97),(1264,114)],
 [(1259,133),(1260,126),(1262,91),(1264,104)]]),
'D2':(1,[311,313,316,318,320,322],(1273,1288),[
 [(1276,163),(1278,157),(1280,145),(1283,143),(1286,172)],
 [(1276,165),(1278,159),(1280,138),(1283,140),(1286,177)],
 [(1276,162),(1278,157),(1280,134),(1283,137),(1286,176)],
 [(1276,159),(1278,156),(1280,140),(1283,143),(1286,170)]]),
'D5':(0,[1251,1254,1257,1260,1263,1264],(255,269),[
 [(257,185),(259,199),(263,202),(267,197)],
 [(257,187),(259,198),(263,201),(267,195)],
 [(257,178),(259,195),(263,198),(267,189)],
 [(257,171),(260,182),(263,188),(267,183)]])
}

def blend_profiles(base,axis,ks,limits,anchors):
    out=np.zeros_like(base)
    lo,hi=limits
    normal=np.arange(lo,hi+1)
    cols=np.arange(876,1310) if axis==0 else np.arange(175,434)
    idx=cols[(cols>=ks[0])&(cols<=ks[-1])]
    view=base[lo-175:hi+1-175,:].T if axis==0 else base[:,lo-876:hi+1-876]
    profiles=[np.zeros(len(normal))]
    for k,points in zip(ks[1:-1],anchors):
        line=view[k-cols[0]]
        n,v=zip(*[(lo,line[0]),*points,(hi,line[-1])])
        p=PchipInterpolator(n,v)(normal)
        profiles.append(p-line)
    profiles.append(np.zeros(len(normal)))
    interp=PchipInterpolator(ks,profiles,axis=0)(idx)
    if axis==0: out[lo-175:hi+1-175,idx-876]=interp.T
    else: out[idx-175,lo-876:hi+1-876]=interp
    return out

def boundaries(low):
    # Leather/gap and skin are separate tonal planes, re-composited with
    # one eased seam. At the ends, taper to the retained contour.
    a=blend_profiles(low,0,[1012,1016,1019,1022,1025,1028,1031,1034,1040],(286,316),[
          [(293,120),(296,105),(298,124),(299,150),(301,181),(305,203),(311,211)],
          [(293,128),(296,110),(298,135),(299,161),(301,185),(305,202),(311,212)],
          [(293,111),(296,104),(298,135),(299,166),(301,190),(306,204),(312,216)],
          [(293,110),(296,103),(298,136),(299,168),(301,190),(307,208),(312,216)],
          [(293,112),(296,105),(298,138),(299,170),(301,192),(307,209),(312,218)],
          [(293,122),(296,110),(298,137),(299,166),(301,190),(307,209),(312,216)],
          [(293,130),(296,113),(298,129),(299,157),(301,186),(307,210),(312,219)]])
    b=blend_profiles(low,1,[333,337,339,341,342,344,345,347,352],(1106,1126),[
          [(1109,127),(1113,135),(1116,153),(1119,174),(1121,205),(1123,213)],
          [(1109,130),(1113,141),(1116,151),(1119,168),(1121,204),(1123,213)],
          [(1110,140),(1113,143),(1116,141),(1119,144),(1121,198),(1123,212)],
          [(1110,140),(1113,141),(1116,139),(1119,140),(1121,200),(1123,213)],
          [(1110,133),(1113,127),(1116,121),(1119,130),(1121,189),(1124,209)],
          [(1110,130),(1113,128),(1116,120),(1119,128),(1121,183),(1124,210)],
          [(1110,132),(1113,129),(1116,120),(1119,130),(1121,175),(1124,203)]])
    return {'A1':a,'A4':b}

def gates(path,images):
    with path.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','station','sigma','image','target_peak','old_peak','wins'])
        items=[('A1',0,range(1019,1038,3),(297,300),(301,307)),('A4',1,range(338,345),(1119,1122),(1110,1117))]
        for zone,axis,stations,new,old in items:
            lo,hi= (293,313) if axis==0 else (1107,1126)
            cross=np.arange(lo,hi)+.5
            for k in stations:
                for s in [.6,1,1.4]:
                    for name,v in images.items():
                        a=lum(v)
                        line=a[lo-175:hi+1-175,k-876] if axis==0 else a[k-175,lo-876:hi+1-876]
                        d=np.diff(gaussian_filter1d(line,s))
                        n,o=(float(d[(cross>=l)&(cross<=r)].max()) for l,r in (new,old))
                        w.writerow([zone,k,s,name,round(n,3),round(o,3),int(n>o)])

def main(original,retained,out):
    base=np.array(Image.open(retained).convert('RGB'),float)
    assert base.shape==(*X.shape,3)
    low=gaussian_filter(lum(base),.8)
    d=boundaries(low)
    for k,(ax,ks,normal,pts) in P.items():
        d[k]=blend_profiles(low,ax,ks,normal,pts)
    assert len(d)==10
    masks=np.stack([abs(v)>.49 for v in d.values()])
    assert masks.sum(axis=0).max()==1
    picture=np.clip(np.rint(base+sum(d.values())[...,None]),0,255)
    changed=(picture!=base).any(axis=2)
    guard=((X>=1264)&(Y>=255)&(Y<=276))|((X>=1267)&(Y>=227)&(Y<=236))|((X>=1288)&(Y>=311)&(Y<=322))
    assert not changed[guard].any()
    ref=registered(original)
    red=picture.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,picture,red,(ref+picture)*.5]
    labels=['ORIGINAL','992 RETENIDA','1030 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    out=Path(out);out.mkdir()
    asim(picture).save(out/'PLANOS_1030_ESTUDIO.png',optimize=True)
    boxes=[]
    with (out/'huellas_1030.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','pixels'])
        for key,m in sorted(zip(d,masks)):
            jj,ii=np.where(m)
            assert jj.size
            w.writerow([key,int((changed&m).sum())])
            boxes.append((key,int(ii.min())+871,int(jj.min())+170,
                              min(1310,int(ii.max())+882),min(434,int(jj.max())+181)))
    sheet(out/'PLANOS_1030_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(out/'PLANOS_1030_RECORTES.jpg',images,boxes,3,labels)
    gates(out/'bordes_1030.csv',dict(original=ref,retained=base,study=picture))
    print(int(changed.sum()))
if __name__=='__main__':main(*sys.argv[1:])
