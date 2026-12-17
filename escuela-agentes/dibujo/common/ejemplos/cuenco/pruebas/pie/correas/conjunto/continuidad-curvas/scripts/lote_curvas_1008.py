"""One ten-change study from 999. Reference pixels are used only for comparison.
Usage: python lote_curvas_1008.py ORIGINAL.png SELECCION_999_ESTUDIO.png OUT [--plan]
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates,gaussian_filter

Y,X=np.indices((259,434),dtype=float)
Y+=175;X+=876
BOXES={'A1':(958,294,990,321),'A3':(1051,327,1078,354),
       'A4':(1104,362,1125,376),'A5':(1061,382,1074,397),
       'B4':(1189,338,1217,360),'C2':(1204,226,1216,237),
       'C3':(1228,225,1247,237),'C4':(1261,213,1272,229),
       'D4':(1245,318,1274,337),'D5':(1252,272,1266,276)}
def smooth(a):
    t=np.clip(a,0,1)
    return t*t*(3-2*t)
def corridor(box):
    l,t,r,b=box
    margin=np.minimum.reduce((X-l+.5,r+.5-X,Y-t+.5,b+.5-Y))
    return smooth(margin/2)
def knots(axis,x,y):
    return PchipInterpolator(x,y)(np.clip(axis,x[0],x[-1]))
def bell(z,s):
    return np.exp(-.5*(z/s)**2)
def sample(a,x,y):
    return np.stack([map_coordinates(a[...,k],(y-175,x-876),order=1,mode='nearest') for k in range(3)],-1)
def params(k):
    z=np.zeros_like(X)
    if k=='A1':
        c=knots(X,[958,960,970,980,990],[308,307,306.5,304,302.5])
        d=knots(X,[958,961,970,980,990],[0,0,3.3,1.9,0])
        return (z,d*bell(Y-c,5),z)
    if k=='A3':
        c=knots(Y,[327,331,339,347,354],[1055,1055,1058,1060,1063])
        d=knots(Y,[327,331,339,347,354],[0,3.1,3,3.5,0])
        delta=(13*bell(X-c-9,3.8)-5*bell(X-c-4.5,2.4))*bell(Y-341,7)
        return (-d*bell(X-c-1,5.5),z,delta)
    if k=='A4':
        w=bell(Y-370,4.2)*smooth((Y-362)/4)
        return(z,z,w*(20*bell(X-1111,4.1)-12*bell(X-1120,3.8)))
    if k=='A5':
        w=bell(X-1069,3.3)
        return(z,z,w*(-43*bell(Y-392,2.6)-14*bell(Y-386,2.1)))
    if k=='B4':
        c=knots(X,[1189,1193,1198,1203,1208,1213,1217],[353,354,353,352,351,351,349])
        d=knots(X,[1189,1193,1198,1203,1208,1213,1217],[0,2.3,3.7,2.6,2.1,2.2,0])
        h=Y-c+d
        return(z,d*bell(Y-c,6),bell(X-1206,10)*(14*bell(h-3.2,2.3)-12*bell(h+3,2)))
    if k=='C2':
        w=bell(X-1210,3.4)*smooth((X-1204)/2.5)*smooth((1217-X)/2.7)
        return(z,z,w*(23*bell(Y-229,1.7)-35*bell(Y-233,1.65)))
    if k=='C3':
        cx=knots(Y,[225,229,232,235,237],[1241,1238,1237,1236,1235.6])
        w=bell(Y-231,3.7)
        return(z,z,w*(35*bell(X-cx,2.45)-17*bell(X-cx-6,2.4)-13*bell(X-cx+6,2.2)))
    if k=='C4':
        w=bell(X-1265.6,3)
        return(z,z,w*(14*bell(Y-215,2.5)-19*bell(Y-221,2.15)+12*bell(Y-226,1.55)))
    if k=='D4':
        c=knots(X,[1245,1249,1259,1264,1269,1274],[334.4,333,330,328.5,328.2,327.5])
        h=Y-c
        return(z,z,bell(X-1263,11)*(18*bell(h-2.6,1.9)-15*bell(h+3,2.5)))
    if k=='D5':
        w=bell(Y-274,1.1)
        return(z,z,w*(12*bell(X-1262,2.65)-2*bell(X-1254,2.1)))
    raise KeyError(k)
def reference(path):
    im=np.asarray(Image.open(path).convert('RGB'))
    m=(237.47354+1.32193154*(Y-175)+.03077790*(X-876),1222.65518+1.3210791*(X-876)-.03008875*(Y-175))
    return Image.fromarray(np.stack([map_coordinates(im[...,k],m,order=1) for k in range(3)],-1))
def plan():
    weights={k:corridor(b) for k,b in BOXES.items()}
    active=np.stack([m>0 for m in weights.values()])
    assert len(BOXES)==10 and active.sum(axis=0).max()==1
    assert not np.any((weights['A5']>0)&(Y>=398))
    assert not np.any((weights['D5']>0)&((X>=1267)|(Y<=271)|(Y>=277)))
    assert not np.any((weights['C3']>0)&(Y>=238))
    assert not np.any((weights['C4']>0)&(X>=1273))
    return weights
def panel(images,names,size):
    w,h=size
    can=Image.new('RGB',(3*(w+8),2*(h+21)),(241,237,230))
    d=ImageDraw.Draw(can)
    for i,(name,im) in enumerate(zip(names,images)):
        x=(i%3)*(w+8)+4;y=(i//3)*(h+21)+4
        d.text((x,y),name,fill=(32,26,25));can.paste(im,(x,y+13))
    return can
def metrics(o,b,c,out):
    tests={
        'A1':(970,305,970,311), 'A3':(1064,346,1072,346),'A4':(1109,368,1122,368),
        'A5':(1069,392,1069,398),'B4':(1210,344,1210,350),'C2':(1210,229,1210,233),
        'C3':(1245,232,1238,232),'C4':(1266,221,1266,226),'D4':(1264,326,1264,332),
        'D5':(1254,274,1262,274)}
    a=[gaussian_filter(np.asarray(i.convert('L'),dtype=float),1.15) for i in (o,b,c)]
    def f(z,x,y):return np.median(z[y-176:y-173,x-877:x-874])
    with out.open('w',newline='') as stream:
        w=csv.writer(stream);w.writerow(('id','x0','y0','x1','y1','reference','999','1008'))
        for k,pos in tests.items():
            x,y,u,v=pos;w.writerow((k,*pos,*(round(float(f(z,u,v)-f(z,x,y)),2) for z in a)))
def run(ref,base,out,dry=False):
    weights=plan()
    if dry:
        print(', '.join(f'{k}:{int((m>0).sum())}' for k,m in weights.items()))
        return
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(base).convert('RGB');assert b.size==(434,259)
    a=np.asarray(b,dtype=float);v=a.copy()
    for k,m in weights.items():
        dx,dy,z=params(k)
        q=(sample(a,X+dx,Y+dy) if np.any(dx) or np.any(dy) else a)+z[...,None]
        v+=(q-a)*m[...,None]
    pix=np.clip(np.rint(v),0,255).astype('uint8')
    c=Image.fromarray(pix);c.save(out/'PLANOS_1008_ESTUDIO.png')
    dif=np.any(pix!=a,axis=-1);assert not np.any(dif&~np.any([m>0 for m in weights.values()],axis=0))
    with (out/'zonas_1008.csv').open('w',newline='') as stream:
        t=csv.writer(stream);t.writerow(('id','x0','y0','x1','y1','allowed_pixels','changed_pixels'))
        for k,m in weights.items():
            n=int((dif&(m>0)).sum());assert n>0
            t.writerow((k,*BOXES[k],int((m>0).sum()),n))
    print(int(dif.sum()))
    red=pix.copy();red[dif]=(.32*red[dif]+.68*np.array([255,29,25])).astype('uint8')
    o=reference(ref);r=Image.fromarray(red);blend=Image.blend(o,c,.5)
    names=('Original','Control 999','Estudio 1008','Rojo vs 999','Original + estudio 50%')
    panel((o,b,c,r,blend),names,b.size).save(out/'PLANOS_1008_PIE.jpg',quality=91,subsampling=0)
    tiles=(o,b,c,r,blend); ww,hh=137,100
    crops=Image.new('RGB',(5*ww,10*hh),(241,237,230));d=ImageDraw.Draw(crops)
    for i,(k,(l,t,rr,bb)) in enumerate(BOXES.items()):
        xx=(l+rr)//2;yy=(t+bb)//2
        for j,(im,n) in enumerate(zip(tiles,names)):
            q=im.crop((xx-31-876,yy-19-175,xx+31-876,yy+19-175)).resize((124,76),Image.Resampling.BICUBIC)
            crops.paste(q,(j*ww+4,i*hh+17));d.text((j*ww+4,i*hh+3),k+' '+n,fill=(32,26,25))
    crops.save(out/'PLANOS_1008_RECORTES.jpg',quality=91,subsampling=0)
    metrics(o,b,c,out/'cotejo_1008.csv')
if __name__=='__main__':
    run(*sys.argv[1:4],dry='--plan' in sys.argv[4:])
