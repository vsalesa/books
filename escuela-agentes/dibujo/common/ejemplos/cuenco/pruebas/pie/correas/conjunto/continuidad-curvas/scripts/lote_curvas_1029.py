"""One ten-edit study: rebuild two failed contours, with eight new neighboring edits."""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
from lote_planos_1015 import asim, lum, registered, X, Y
from lote_siluetas_1017 import sheet

# Tangential stations, centerline in the measured target, normal radius, gain.
SPECS={
 'A3':(1,[327,333,341,349,357,360],[1062,1063,1065,1066,1068,1069],8,.71),
 'A4':(1,[337,341,345,349,352],[1116,1117,1118,1118,1118],11,.78),
 'B2':(1,[320,324,328,332,334,337],[1221,1222,1223,1225,1226,1227],9,.74),
 'B3':(0,[1152,1156,1159,1163,1165],[339,339,339,339,340],6,.82),
 'C1':(0,[1131,1134,1137,1140,1143],[201,201,202,203,204],8,.77),
 'C3':(1,[227,230,232,236,240,242],[1236,1236,1235,1233,1233,1233],7,.74),
 'D1':(1,[277,280,284,287,290],[1282,1282,1284,1284,1284],7,.67),
 'D3':(1,[291,295,298,302,307,310,313],[1280,1281,1281,1280,1279,1278,1277],6,.76),
}

def smoothstep(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)

def taper(along,k):
    return smoothstep((along-k[0])/(k[1]-k[0]))*smoothstep((k[-1]-along)/(k[-1]-k[-2]))

def band(field,spec):
    axis,ks,cs,radius,gain=spec
    along,cross=(X,Y) if axis==0 else (Y,X)
    path=PchipInterpolator(ks,cs)(np.clip(along,ks[0],ks[-1]))
    normal=abs(cross-path)/radius
    return np.maximum(0,1-normal*normal)**2*taper(along,ks)*gain*np.clip(field,-53,53)

def anchored_face(base, low, ks, centers, offsets, values, mix):
    # Rebuild an explicitly shaped normal profile. Keep the retained high-frequency
    # detail, but replace the old low-frequency boundary (including its late ridge).
    out=np.zeros_like(base)
    xs=range(ks[0],ks[-1]+1)
    for x in xs:
        center=float(PchipInterpolator(ks,centers)(x))
        row=np.arange(175,434)
        u=row-center
        ix=x-876
        q=np.array(values,float)
        if q.ndim==2:
            q=PchipInterpolator(ks,q,axis=0)(x)
        low0=np.interp(center+offsets[0],row,low[:,ix])
        low1=np.interp(center+offsets[-1],row,low[:,ix])
        target=PchipInterpolator(offsets,[low0,*q,low1])(np.clip(u,offsets[0],offsets[-1]))
        normal=smoothstep((u-offsets[0])/2)*smoothstep((offsets[-1]-u)/2)
        out[:,ix]=normal*taper(x,ks)*mix*(target-low[:,ix])
    return out

def main(original, retained, target):
    base=np.asarray(Image.open(retained).convert('RGB'),float)
    assert base.shape==(*X.shape,3)
    ref=registered(original)
    low=gaussian_filter(lum(base),.95)
    field=gaussian_filter(lum(ref)-lum(base),1.25)
    changes={k:band(field,spec) for k,spec in SPECS.items()}
    # A1 the exit is placed at the measured hue boundary, not the old hard edge.
    changes['A1']=anchored_face(lum(base),low,[1011,1016,1022,1028,1034,1039,1043],
      [299,299,298,297,298,300,301],[-14,-10,-7,-5,-2,1,6,11],
      [[172,170,135,106,159,189],[174,171,138,108,155,192],
       [165,163,126,104,144,191],[161,164,128,106,153,196],
       [170,164,129,111,156,194],[153,151,121,112,150,189],[149,148,128,119,152,184]],.87)
    # D4: one shaped contact face; draw neither a new lip nor a second sole.
    changes['D4']=anchored_face(lum(base),low,[1251,1254,1258,1262,1266,1270,1273],
      [330,330,329,328,327,328,328],[-6,-3,-1,1,4,8,12,16,19],
      [[142,124,145,166,158,150,151],[139,125,144,170,158,148,146],
       [136,127,146,168,155,144,142],[135,126,145,169,154,144,143],
       [138,128,147,170,156,145,144],[142,129,148,172,160,151,148],
       [143,131,150,173,163,154,152]],.81)
    changes['D4']*=smoothstep((346-Y)/3)
    changes['D1']*=smoothstep((1290-X)/2)
    order=['A1','A3','A4','B2','B3','C1','C3','D1','D3','D4']
    masks=np.array([np.abs(changes[k])>.55 for k in order])
    assert masks.sum(axis=0).max()==1
    picture=np.asarray(asim(base+sum(changes.values())[:,:,None]),float)
    changed=(picture!=base).any(axis=-1)
    assert min((masks&changed).sum(axis=(1,2)))>=14
    assert not changed[(Y>=278)&(X>=1290)&(Y<291)].any()
    assert not changed[(Y>=253)&(Y<=277)&(X>=1247)&(X<=1272)].any()
    assert not changed[(Y>=346)&(X>=1251)&(X<=1273)].any()
    target=Path(target);target.mkdir()
    asim(picture).save(target/'CURVAS_1029_ESTUDIO.png',optimize=True)
    red=picture.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,picture,red,(ref+picture)*.5]
    labels=['ORIGINAL','992 RETENIDA','1029 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(target/'CURVAS_1029_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    boxes=[]
    tones=[lum(v) for v in (ref,base,picture)]
    sums=[0,0,0]
    with (target/'curvas_1029.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['id','pixels','x','y','ref','992','1029'])
        for key,mask in zip(order,masks):
            j,i=np.where(mask)
            boxes.append((key,max(876,int(i.min())+871),max(175,int(j.min())+170),
                          min(1310,int(i.max())+882),min(434,int(j.max())+181)))
            axis=SPECS[key][0] if key in SPECS else 0
            along=X if axis==0 else Y
            v=along[mask]
            for q in (.25,.5,.75):
                k=round(float(np.quantile(v,q)))
                pick=np.where(along==k,abs(changes[key]),-1)
                yy,xx=np.unravel_index(np.argmax(pick),pick.shape)
                a,b,c=[float(v[yy,xx]) for v in tones]
                writer.writerow([key,int((changed&mask).sum()),xx+876,yy+175,
                                 *[round(t,2) for t in (a,b,c)]])
                err=abs(c-a)-abs(b-a)
                sums[0 if err<-.1 else 2 if err>.1 else 1]+=1
    sheet(target/'CURVAS_1029_RECORTES.jpg',images,boxes,3,labels)
    print('edits',len(order),'pixels',int(changed.sum()),'probes',sums)

if __name__=='__main__':
    main(*sys.argv[1:])
