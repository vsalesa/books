"""One ten-edit batch using anchored low-frequency profiles, not reference texture."""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
from lote_planos_1015 import asim, lum, registered, X, Y
from lote_siluetas_1017 import sheet

# Axis: 0 means stations along x, 1 means stations along y.
# Each profile has compact normal support and vanishes at both along-axis endpoints.
SPECS = {
 'A1': (0,[1011,1016,1022,1028,1034,1040],[296,296,297,298,299,301],11,.66,43),
 'A2': (1,[288,292,295,298,301,304,306],[1095,1099,1101,1103,1104,1105,1107],5,.65,26),
 'A5': (0,[1115,1117,1120,1123,1126],[379,379,377,376,375],7,.59,32),
 'B1': (0,[1114,1116,1121,1126,1131,1136,1141,1146,1148],
       [310,310,312,312,316,317,320,323,324],10,.54,40),
 'B2': (0,[1189,1192,1196,1200,1204,1206],[302,303,306,308,310,311],5,.64,26),
 'B4': (0,[1189,1193,1196,1199,1202,1205],[354,352,351,350,350,349],8,.60,33),
 'C2': (0,[1191,1194,1198,1202,1206,1210],[225,225,228,230,231,232],7,.60,30),
 'C4': (1,[203,206,209,212,215,218,221],[1263,1261,1261,1259,1257,1257,1257],7,.66,34),
 'D4': (0,[1252,1254,1258,1262,1266,1270,1273],[333,333,334,334,333,332,330],11,.58,38),
 'D5': (0,[1245,1247,1251,1255,1258,1260],[271,271,271,271,270,270],9,.70,11),
}

def smoothstep(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)

def raster_delta(delta, spec):
    axis,ks,cs,radius,gain,cap=spec
    along,cross=(X,Y) if axis==0 else (Y,X)
    path=PchipInterpolator(ks,cs)(np.clip(along,ks[0],ks[-1]))
    normal=abs(cross-path)/radius
    span=smoothstep((along-ks[0])/(ks[1]-ks[0]))*smoothstep((ks[-1]-along)/(ks[-1]-ks[-2]))
    mask=np.maximum(0,1-normal*normal)**2*span
    return mask*gain*np.clip(delta,-cap,cap)

def main(original, retained, target):
    base=np.asarray(Image.open(retained).convert('RGB'),float)
    assert base.shape==(*X.shape,3)
    ref=registered(original)
    # Average out pores and grain before measuring profile differences.
    delta=gaussian_filter(lum(ref)-lum(base),1.25)
    changes={}
    for key,spec in SPECS.items():
        field=(gaussian_filter(lum(ref)-lum(base),2.6)-4.83) if key=='D5' else delta
        edits=raster_delta(field,spec)
        if key=='D4':  # do not paint into D3 above, or reach the lower sole edge
            edits*=smoothstep((Y-326)/4)*smoothstep((345-Y)/4)
        if key=='C4':
            edits*=smoothstep((1267-X)/2)  # outer outline stays byte-identical
        changes[key]=edits
    masks=np.array([np.abs(change)>.55 for change in changes.values()])
    assert masks.sum(axis=0).max()==1
    picture=np.asarray(asim(base+sum(changes.values())[:,:,None]),float)
    changed=(picture!=base).any(axis=-1)
    assert min((masks&changed).sum(axis=(1,2)))>=14
    assert not changed[(Y>=253)&(Y<=280)&(X>=1264)&(X<=1272)].any()
    assert not changed[(Y>=203)&(Y<=221)&(X>=1267)&(X<=1300)].any()
    assert not changed[(Y>=316)&(X>=1274)&(Y<=350)].any()
    assert not changed[(Y>=345)&(X>=1252)&(X<=1273)].any()
    target=Path(target);target.mkdir()
    asim(picture).save(target/'ANCLAJES_1028_ESTUDIO.png',optimize=True)
    red=picture.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,picture,red,(ref+picture)*.5]
    labels=['ORIGINAL','992 RETENIDA','1028 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(target/'ANCLAJES_1028_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    tones=[lum(v) for v in (ref,base,picture)]
    sums=[0,0,0]
    with (target/'anclajes_1028.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['id','pixels','x','y','ref','992','1028'])
        for key,mask in zip(SPECS,masks):
            j,i=np.where(mask)
            boxes.append((key,max(876,int(i.min())+871),max(175,int(j.min())+170),
                          min(1310,int(i.max())+882),min(434,int(j.max())+181)))
            # Pick the center of the correction at quarter, midpoint and three-quarters,
            # independent of the post-run error (not statistical acceptance).
            axis,ks,*_=SPECS[key]
            along=X if axis==0 else Y
            for q in (.25,.5,.75):
                k=round(ks[0]+q*(ks[-1]-ks[0]))
                pick=np.where(along==k,abs(changes[key]),-1)
                yy,xx=np.unravel_index(np.argmax(pick),pick.shape)
                a,b,c=[float(v[yy,xx]) for v in tones]
                writer.writerow([key,int((changed&mask).sum()),xx+876,yy+175,
                                 *[round(t,2) for t in (a,b,c)]])
                err=abs(c-a)-abs(b-a)
                sums[0 if err<-.1 else 2 if err>.1 else 1]+=1
    sheet(target/'ANCLAJES_1028_RECORTES.jpg',images,boxes,3,labels)
    print('edits',len(SPECS),'pixels',int(changed.sum()),'probes',sums)

if __name__=='__main__':
    main(*sys.argv[1:])
