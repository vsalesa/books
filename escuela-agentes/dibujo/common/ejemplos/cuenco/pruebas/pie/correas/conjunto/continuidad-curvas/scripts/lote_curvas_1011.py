"""One composition from 1010; bounded continuous profiles, no reference pixel transfer."""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import PchipInterpolator
from lote_planos_1009 import X,Y,ease,registered,asim,panels
BOX={'A1':(1013,1036,283,307),'B1':(1109,1129,300,318),'B2':(1136,1177,273,298),'B3':(1134,1146,317,331),'C1':(1138,1150,195,216),'C4':(1262,1285,209,223),'D1':(1259,1274,240,253),'D2a':(1277,1297,258,276),'D2b':(1281,1294,312,321),'D3':(1261,1277,315,322)}
def track(u,k,v):
    return PchipInterpolator(k,v)(np.clip(u,k[0],k[-1]))
def envelope(name):
    l,r,t,b=BOX[name]
    return ease((X-l)/3)*ease((r-X)/3)*ease((Y-t)/2)*ease((b-Y)/2)
def band(u,path,r):
    return ease(1-abs(u-path)/r)
def calculate(a):
    g=a@[.2126,.7152,.0722]
    low=gaussian_filter(g,.85)
    def drift(horizontal, d):
        xy=(Y-175,X+d-876) if horizontal else (Y+d-175,X-876)
        return map_coordinates(low,xy,order=1,mode='nearest')-low
    f={}
    f['A1']=drift(False,track(X,[1013,1016,1024,1032,1036],[0,2.7,4.6,4.8,0]))-8*band(Y,track(X,[1016,1024,1032],[289,291,292]),5)
    f['B1']=-24*band(Y,track(X,[1110,1116,1124,1128],[305,307,309,310]),4.6)
    f['B2']=.70*(gaussian_filter(g,(2.3,.7))-g)*band(Y,track(X,[1136,1140,1148,1156,1164,1172],[276,278,282,285,288,291]),10)
    f['B3']=drift(False,-track(X,[1134,1138,1142,1146],[0,2.5,2.8,0]))
    f['C1']=drift(False,track(X,[1138,1140,1144,1148,1150],[2,5.1,4.8,1.3,0]))
    f['C4']=drift(True,-track(Y,[209,212,216,220,223],[0,3.8,7.7,7.6,0]))
    left=track(Y,[241,246,250,253],[1265,1266,1267,1269])
    f['D1']=19*band(X,left,3.8)-20*band(X,left+4,3)
    f['D2a']=drift(True,-track(Y,[258,260,266,272,276],[0,3.6,3.0,2.9,0]))
    f['D2b']=drift(True,track(Y,[312,314,316,318,320,321],[0,1.9,3.5,4.1,4.6,0]))
    f['D3']=drift(True,-track(Y,[315,317,319,320,321,322,323],[0,1.1,1.9,2,2.1,2.4,0]))-16*band(X,track(Y,[315,319,322],[1270,1268,1266]),4.5)*ease((Y-317)/3)
    return {k:np.clip(v,-65,65)*envelope(k) for k,v in f.items()}
def main():
    p=argparse.ArgumentParser()
    for key in ('reference','base','out'):p.add_argument(key)
    p.add_argument('--preflight',action='store_true'); q=p.parse_args()
    base=np.array(Image.open(q.base).convert('RGB'),float)
    assert base.shape==(259,434,3)
    f=calculate(base)
    masks=np.stack([np.abs(v)>.5001 for v in f.values()])
    assert len(f)==10 and masks.sum(0).max()==1 and int(masks.sum((1,2)).min())>=10
    hold=(((Y>=296)&(Y<=310)&(X>=1281))|((Y>=265)&(Y<=280)&(X>=1254)&(X<=1267))|
          ((X==1132)&(Y>=295)&(Y<=328))|((X==1152)&(Y>=185)&(Y<=220))|((Y==254)&(X>=1256))|
          ((Y>=220)&(Y<=225)&(X>=1258)&(X<=1260)))
    assert not np.any(hold&masks.any(0))
    print(dict(zip(f,masks.sum((1,2)).tolist())))
    if q.preflight:return
    study=np.clip(np.rint(base+sum(f.values())[...,None]),0,255)
    changed=(study!=base).any(-1)
    assert not np.any(changed & (hold|~masks.any(0)))
    out=Path(q.out);out.mkdir(exist_ok=True)
    asim(study).save(out/'CURVAS_1011_ESTUDIO.png')
    mark=study.copy();mark[changed]=.35*study[changed]+.65*np.array([255,20,20])
    ref=registered(q.reference)
    labels=('ORIGINAL','1010 - CONTROL','1011 - ESTUDIO','ROJO vs 1010','SUPERPOSICION 50%')
    rows=[]
    with (out/'zonas_1011.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['zone','changed','x_min','y_min','x_max','y_max'])
        for key,m in zip(f,masks):
            yy,xx=np.where(changed&m);assert len(yy)>=10
            l,r,t,b=BOX[key];rows.append((key,l-4,t-4,r+5,b+5))
            writer.writerow([key,len(yy),xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175])
    panels(out/'CURVAS_1011_PIE.jpg',ref,base,study,mark,[('PIE / FOOT',876,175,1310,434)],1,labels)
    panels(out/'CURVAS_1011_RECORTES.jpg',ref,base,study,mark,rows,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':main()
