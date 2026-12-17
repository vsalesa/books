"""One study, 1009; reconstruct material planes without moving or copying pixels."""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import PchipInterpolator
Y,X=np.indices((259,434),dtype=float)
Y+=175;X+=876
# Along-stroke stations, center, cross-stroke extent, (offset, level delta).
# Endpoints and offsets describe independent faces rather than one warped band.
S={
'A1':(X,Y,[969,975,980,985,990],[300,298,297,296,295],[-2,0,2.4,4.2,6.0],[0,-25,-14,0,0]),
'A3':(Y,X,[341,344,346,348,351],[1065,1066,1066,1066,1066],[-4,-2,0,2,4.8,7.5],[0,-8,-19,-2,23,0]),
'A4':(Y,X,[363,367,371,373,378],[1116,1115,1113,1111,1109],[-6,-3,0,3,7,13,16],[0,9,16,-14,-32,-20,0]),
'A5':(X,Y,[1062,1065,1068,1070,1073],[394.3,394.1,393.6,393.5,393],[-5,-2,0,2,4,6,9],[0,-9,-28,-14,1,16,0]),
'B4':(X,Y,[1188,1192,1196,1200,1205,1208],[358,357,355,354,352,351],[-6,-3,0,2,4,7,11],[0,-2,19,23,11,-8,0]),
'C2':(X,Y,[1203,1206,1210,1212,1215],[227.5,227.5,228.5,228.5,229],[-4,-2,0,2.4,4.8,7.5],[0,8,33,12,-16,0]),
'C3':(Y,X,[226,230,232,234,236,238],[1238,1236,1235,1234,1233,1233],[-5,-3,-1.2,1.3,3,4.5,5.5],[0,5,30,40,9,-8,0]),
'C4':(X,Y,[1262,1264,1266,1267.8],[222,221,220.3,220],[-5,-2.5,0,2,4.5,7.7],[0,-8,-28,-25,2,0]),
'D4':(X,Y,[1245.5,1249,1253,1257,1260],[330.5,329.7,328.8,328,327],[-8,-5,-2,0,2,5,8],[0,-6,-19,-32,-14,3,0]),
}
def ease(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)
def sfield(along,cross,k,c,off,vals):
    path=PchipInterpolator(k,c)(np.clip(along,k[0],k[-1]))
    end=np.minimum(ease((along-k[0])/3),ease((k[-1]-along)/3))
    d=cross-path
    f=PchipInterpolator(off,vals)(np.clip(d,off[0],off[-1]))*end
    f[(d<=off[0])|(d>=off[-1])]=0
    return f
def deltas(a):
    f={k:sfield(*args) for k,args in S.items()}
    y=a@[.2126,.7152,.0722]
    # Replace the isolated vertical shoulder bump, not the underlying lateral shadow.
    t=np.clip((Y-270)/8,0,1)
    env=(1-t)*y[270-175][None,:]+t*y[278-175][None,:]
    f['D5']=np.clip(env-y,-12,7)*ease((X-1258.2)/2)*ease((1266.7-X)/2)*ease((Y-271)/1.8)*ease((277.9-Y)/1.8)
    # Guard the nearby knot return and protect the leather/contact edge.
    f['C3'][(X>=1240)|(Y>=238)]=0
    f['D5'][X>=1267]=0
    return f
def registered(path):
    v=np.asarray(Image.open(path).convert('RGB'),float)
    y=Y-175;x=X-876
    c=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    return np.stack([map_coordinates(v[:,:,k],c,order=1) for k in range(3)],-1)
def asim(v):return Image.fromarray(np.uint8(np.clip(np.rint(v),0,255)))
def panels(outs,ref,base,after,mark,boxes,zoom,labels=None):
    ims=[ref,base,after,mark,(ref+after)*.5]
    labels=labels or ['ORIGINAL','1008 - CONTROL','1009 - ESTUDIO','ROJO vs 1008','SUPERPOSICION 50%']
    sizes=[((x1-x0)*zoom,(y1-y0)*zoom) for (_,x0,y0,x1,y1) in boxes]
    w=max(x for x,y in sizes);h=sum(y+19 for x,y in sizes)
    out=Image.new('RGB',(5*(w+4),h+26),'#eee6da')
    d=ImageDraw.Draw(out)
    for i,lab in enumerate(labels):d.text((i*(w+4)+2,6),lab,fill='#28201e')
    y0=26
    for (name,l,t,r,b),(ww,hh) in zip(boxes,sizes):
        d.text((3,y0),name,fill='#28201e');y0+=19
        for i,arr in enumerate(ims):
            out.paste(asim(arr[t-175:b-175,l-876:r-876]).resize((ww,hh),Image.Resampling.NEAREST),(i*(w+4),y0))
        y0+=hh
    out.save(outs,quality=91,subsampling=0)
def main():
    q=argparse.ArgumentParser()
    for name in ['reference','base','out']:q.add_argument(name)
    q.add_argument('--plan',action='store_true');p=q.parse_args()
    a=np.asarray(Image.open(p.base).convert('RGB'),float);assert a.shape==(259,434,3)
    f=deltas(a)
    masks={k:abs(v)>.49 for k,v in f.items()}
    footprints=np.stack(list(masks.values()))
    assert len(masks)==10 and np.max(np.sum(np.stack([v!=0 for v in f.values()]),axis=0))==1 and all(v.sum()>10 for v in masks.values())
    protected=((X>=1267)&(Y>=271)&(Y<=277))|((X>=1240)&(X<=1247)&(Y>=226)&(Y<=242))|((X>=1273)&(Y>=211)&(Y<=232))|((X>=1074)&(X<=1076)&(Y>=384)&(Y<=408))|((X>1208)&(X<1230)&(Y>=346)&(Y<=370))
    assert not np.any(footprints.any(0)&protected)
    print({k:int(m.sum()) for k,m in masks.items()})
    if p.plan:return
    out=Path(p.out);out.mkdir(parents=True,exist_ok=True)
    b=np.clip(np.rint(a+sum(f.values())[...,None]),0,255)
    changed=np.any(a!=b,axis=-1)
    assert not np.any(changed & (~footprints.any(0)|protected))
    asim(b).save(out/'PLANOS_1009_ESTUDIO.png')
    mark=b.copy();mark[changed]=.35*b[changed]+.65*np.array([255,20,20])
    ref=registered(p.reference)
    boxes=[]
    with (out/'zonas_1009.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['zone','changed','x_min','y_min','x_max','y_max'])
        for k,m in masks.items():
            yy,xx=np.where(changed&m);assert len(yy)>10
            l,t,r,h=xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175
            writer.writerow([k,len(yy),l,t,r,h]);boxes.append((k,l-4,t-4,r+5,h+5))
    panels(out/'PLANOS_1009_PIE.jpg',ref,a,b,mark,[('PIE / FOOT',876,175,1310,434)],1)
    panels(out/'PLANOS_1009_RECORTES.jpg',ref,a,b,mark,boxes,3)
if __name__=='__main__':main()
