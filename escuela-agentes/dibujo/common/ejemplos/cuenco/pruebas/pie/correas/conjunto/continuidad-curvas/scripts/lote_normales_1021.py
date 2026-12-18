"""One ten-edit trial: bounded strap sections and a sole reconstructed in normals."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.ndimage import map_coordinates, gaussian_filter
from lote_planos_1015 import X,Y,registered,asim,lum,ease
from lote_reconstruccion_1019 import section
from lote_empalmes_1020 import reshape
from lote_siluetas_1017 import sheet

def curve(s,v,g):
    return PchipInterpolator(s,v)(np.clip(g,s[0],s[-1]))

def sole(base):
    # Center and radius from paired boundaries, not an isolated shadow.
    s=[1213,1223,1231,1240,1250,1260,1270,1280,1290,1297]
    top=np.array([348,350,346,344,342,340,336,332,327,320],float)
    bottom=np.array([363,367,365,363,361,361,357,353,347,333],float)
    line=CubicSpline(s,(top+bottom)/2,bc_type='natural')
    u=np.clip(X,s[0],s[-1]).copy()
    for _ in range(5):
        d=line(u)-Y;p=line(u,1)
        u=np.clip(u-((u-X)+d*p)/np.maximum(.55,1+p*p+d*line(u,2)),s[0],s[-1])
    y=line(u); slope=line(u,1); scale=np.hypot(slope,1)
    signed=((Y-y)-slope*(X-u))/scale
    radius=curve(s,(bottom-top)/2,u)/scale
    q=signed/radius
    # Draw face profile in normal coordinates, with no imported reference pixels.
    w=ease((q+1.25)/.38)*ease((1.17-q)/.36)
    w*=ease((u-1213)/15)*ease((1297-u)/9)
    # Local lighting follows the tangent. Texture from a short source strip of 992
    # is transported along rather than rescaled vertically with the whole heel.
    center=curve(s,[154,160,151,145,144,140,146,151,147,155],u)
    shape=np.interp(q,[-1.35,-1,-.60,-.20,.18,.52,.79,1.05,1.25],
                       [20,11,8,1,-2,-18,-27,-12,8])
    src_u=1185+.36*(u-1213)
    src_v=361+.05*(src_u-1185)+q*8
    tex=lum(base)-gaussian_filter(lum(base),(1.4,2.4))
    micro=map_coordinates(tex,(src_v-175,src_u-876),order=1)
    donor=np.median(base[176:188,311:332],axis=(0,1))
    paint=(center+shape+np.clip(micro,-17,17))[...,None]+(donor-lum(donor))
    return w[...,None]*(paint-base)

def build(base):
    out={}
    out['A1']=reshape(base,0,[985,992,1003,1014,1024,1034,1041],
        [[301,302,301,301,302,304,306]],[[301,300,301,300,299,301,306]],
        [[292,292,292,292,292,293,297],[310,310,311,310,311,313,314]])
    out['A1']+=section(0,[989,1000,1013,1024,1034,1041],[301,301,300,300,301,303],
        [-8,-4,-1,2,5,9],[[0,0,0,0,0,0],[0,-14,-13,-4,0,0],
        [0,-15,-19,-10,-2,0],[0,-17,-32,-23,-7,0],
        [0,-8,-24,-21,-9,0],[0,0,0,0,0,0]])
    out['A4']=section(1,[336,341,348,356,362,369,375],[1110,1114,1115,1115,1115,1112,1107],
        [-7,-3,0,2,5,9],[[0,0,0,0,0,0],[0,4,9,-14,-5,0],[0,5,13,-24,-8,0],
        [0,3,14,-26,-10,0],[0,3,12,-21,-9,0],[0,0,9,-14,-6,0],[0,0,0,0,0,0]])
    out['B2']=reshape(base,0,[1152,1158,1168,1178,1188,1194],
        [[284,285,289,293,299,304]],[[284,286,289,296,299,304]],
        [[278,279,282,285,294,299],[293,295,301,306,309,312]])
    out['B2']+=section(0,[1150,1158,1168,1178,1187],[283,286,289,296,298],
        [-6,-3,-1,2,4,8],[[0,0,0,0,0,0],[0,-9,-11,11,7,0],
        [0,-7,-13,9,4,0],[0,-1,-3,3,1,0],[0,0,0,0,0,0]])
    out['B3']=section(0,[1142,1148,1158,1168,1178,1184],[323,326,333,341,343,346],
        [-10,-6,-3,0,3,6],[[0,0,0,0,0,0],[0,5,-18,-13,-12,0],
        [0,9,-16,-12,-12,0],[0,6,-14,-9,-7,0],[0,2,-10,-6,-4,0],[0,0,0,0,0,0]])
    out['B4']=section(0,[1199,1206,1212,1218,1222],[352,352,352,349,349],
        [-6,-3,-1,0,2,4,7],[[0,0,0,0,0,0,0],[0,10,26,32,12,-4,0],
        [0,13,39,58,12,-2,0],[0,4,12,15,2,-3,0],[0,0,0,0,0,0,0]])
    out['C1']=reshape(base,0,[1141,1147,1157,1167,1174],
        [[204,207,212,215,221]],[[204,209,213,218,221]],
        [[197,201,208,211,217],[211,216,220,224,228]])
    out['C1']+=section(0,[1141,1147,1157,1167,1174],[204,209,213,218,221],
        [-5,-2,0,2,5],[[0,0,0,0,0],[0,4,6,-7,0],[0,8,8,-9,0],[0,8,11,-11,0],[0,0,0,0,0]])
    out['C2']=section(0,[1214,1216,1220,1224,1228,1230],[242,241,242,242,242,242],
        [-8,-4,-1,3,8,13],[[0,0,0,0,0,0],[0,-20,-42,-37,-20,0],
        [0,-9,-32,-43,-40,0],[0,-9,-32,-43,-38,0],
        [0,-4,-22,-22,-2,0],[0,0,0,0,0,0]])
    # C4 targets the coherent turn but does not touch the retained D1 zone.
    out['C4']=reshape(base,1,[180,185,191,197,202,208,214,220,225,230],
        [[1262,1272,1277,1279,1278,1274,1270,1266,1268,1270]],
        [[1262,1271,1275,1275,1276,1277,1278,1274,1272,1270]],
        [[1250,1259,1265,1267,1267,1265,1261,1258,1260,1262],
         [1270,1280,1285,1286,1287,1286,1286,1283,1282,1280]],smooth=True)
    out['C4']+=section(1,[191,201,208,214,220,225,230],[1275,1275,1277,1277,1274,1272,1270],
        [-10,-7,-4,-2,0,3,6],[[0]*7,[0,8,11,19,-8,-4,0],[0,7,16,19,-6,-3,0],
         [0,12,32,29,-8,-7,0],[0,9,10,14,-13,-7,0],[0,-1,7,7,-10,-5,0],[0]*7])
    out['D3']=section(1,[292,297,300,306,311,314],[1278,1279,1280,1279,1277,1276],
        [-5,-3,-1,1,4,7],[[0,0,0,0,0,0],[0,0,5,15,11,0],[0,0,6,18,14,0],
        [0,0,7,15,10,0],[0,0,4,8,5,0],[0,0,0,0,0,0]])
    out['D4']=sole(base)
    # No additive material overlap at the B4-to-sole seam.
    b4Own=(X<1222)&(Y<=356)&(Y>=343)
    out['B4']=np.where(b4Own[...,None],out['B4'],0)
    out['D4']=np.where(b4Own[...,None],0,out['D4'])
    return out

def main():
    orig,base_path,dest=sys.argv[1:]
    dest=Path(dest)
    base=np.array(Image.open(base_path).convert('RGB'),float)
    assert base.shape==(*X.shape,3)
    ref=registered(orig)
    out=build(base)
    active=np.array([np.max(abs(v),axis=-1)>.55 for v in out.values()])
    assert len(out)==10
    assert active.sum(0).max()==1
    dst=np.asarray(asim(base+sum(out.values())),float)
    changed=np.any(dst!=base,axis=-1)
    assert np.all((changed[None,:,:]&active).sum(axis=(1,2))>20)
    for l,t,r,b in [(1290,202,1301,226),(1283,237,1300,256),(1248,270,1264,290),
                     (1256,301,1263,307),(1233,380,1270,388),(1042,287,1047,320)]:
        assert not changed[t-175:b-175,l-876:r-876].any(),(l,t,r,b)
    dest.mkdir(exist_ok=False)
    asim(dst).save(dest/'NORMALES_1021_ESTUDIO.png',optimize=True)
    red=dst.copy();red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1021 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(dest/'NORMALES_1021_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    for n,m in zip(out,active):
        yi,xi=np.where(m)
        boxes.append((n,max(876,871+int(xi.min())),max(175,170+int(yi.min())),
                      min(1310,882+int(xi.max())),min(434,181+int(yi.max()))))
    sheet(dest/'NORMALES_1021_RECORTES.jpg',images,boxes,3,labels)
    key={'A1':[(1014,300),(1025,299),(1034,302)],'A4':[(1115,348),(1117,356),(1117,362)],
         'B2':[(1158,286),(1168,289),(1178,294)],'B3':[(1148,322),(1158,327),(1168,339)],
         'B4':[(1206,352),(1212,352),(1218,349)],'C1':[(1147,208),(1157,213),(1167,217)],
         'C2':[(1220,239),(1224,242),(1224,245)],'C4':[(1273,208),(1273,214),(1273,220)],
         'D3':[(1279,300),(1279,306),(1281,309)],'D4':[(1231,353),(1253,354),(1279,345)]}
    sm=[gaussian_filter(lum(v),1.2) for v in (ref,base,dst)]
    with (dest/'normales_1021.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1021'])
        for n,m in zip(out,active):
            for x,y in key[n]:w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in sm]])
    print('Changed pixels:',int(changed.sum()))
if __name__=='__main__':main()
