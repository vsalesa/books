"""One ten-edit composition using native material levels and bounded tone fields."""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
from lote_planos_1009 import X,Y,ease,registered,asim,panels
BOX={'A1':(1013,1037,295,312),'A3':(1056,1073,340,359),'A4':(1107,1122,358,375),'A5':(1060,1073,388,398),'B1':(1109,1128,312,326),'C2':(1204,1219,228,240),'C3':(1240,1253,234,248),'C4':(1263,1286,208,229),'D4':(1249,1272,328,339),'D5':(1251,1266,269,283)}
def band(d,r): return ease(1-np.abs(d)/r)
def gate(k):
    l,r,t,b=BOX[k];return ease((X-l)/2.4)*ease((r-X)/2.4)*ease((Y-t)/2)*ease((b-Y)/2)
def ramp(q,k,v):return PchipInterpolator(k,v)(np.clip(q,k[0],k[-1]))
def fields(a):
    g=a@[.2126,.7152,.0722]; low=gaussian_filter(g,1.15)
    f={}
    f['A1']=-np.maximum(low-ramp(Y,[295,299,304,308,312],[124,164,203,218,230]),0)
    f['A3']=-40*band(X-ramp(Y,[340,344,348,352,358],[1063,1064,1064,1065,1066])+1.5,6)
    f['A4']=.83*(gaussian_filter(g,(1.05,2.4))-g)*band(X-ramp(Y,[358,362,366,370,374],[1116,1115,1114,1113,1111]),7)
    f['A5']=-45*band(Y-ramp(X,[1060,1064,1068,1073],[393,394,394,396]),5.2)
    f['B1']=-34*band(Y-ramp(X,[1110,1112,1116,1120,1124,1128],[315,316,317,317,319,320]),6.7)
    f['C2']=-np.maximum(low-ramp(Y,[228,231,234,238,240],[151,140,110,133,156]),0)
    f['C3']=-39*band(X-ramp(Y,[234,237,241,245,248],[1245,1246,1246,1247,1248]),6.8)
    # Native foreground and background samples define ONE coverage edge.
    center=ramp(Y,[208,212,214,216,218,220,224,227,229],[1276,1278,1278,1277,1275,1274,1273,1271,1270])
    fg=np.median(low[:,1263-876:1266-876],axis=1)[:,None]
    bg=np.median(low[:,1282-876:1286-876],axis=1)[:,None]
    cover=ease((X-center+2.6)/5.2)
    model=(1-cover)*fg+cover*bg
    w=ease((Y-208)/4)*ease((229-Y)/3)*ease((X-1263)/4)*ease((1286-X)/4)
    f['C4']=(model-low)*w/np.maximum(gate('C4'),1e-8)
    f['D4']=np.maximum(ramp(Y,[328,331,335,338,339],[135,166,176,145,132])-low,0)
    f['D5']=np.maximum(ramp(Y,[269,273,277,281,283],[192,211,210,207,197])-low,0)
    return {k:np.clip(v,-78,78)*gate(k) for k,v in f.items()}
def main():
    parser=argparse.ArgumentParser()
    for k in ('reference','base','out'):parser.add_argument(k)
    parser.add_argument('--preflight',action='store_true'); q=parser.parse_args()
    base=np.array(Image.open(q.base).convert('RGB'),float);assert base.shape==(259,434,3)
    f=fields(base); masks=np.stack([np.abs(v)>.5001 for v in f.values()])
    hold=(((X<=1075)&(X>=1055)&(Y==400))|((X==1132)&(Y>=295)&(Y<=328))|((X==1202)&(Y>=218)&(Y<=240))|
          ((X>=1267)&(Y>=268)&(Y<=281))|((Y==208)&(X>=1257)&(X<=1285))|((X==1272)&(Y>=328)&(Y<=339))|
          ((X>=1055)&(X<=1075)&(Y>=332)&(Y<=336)))
    assert len(f)==10 and masks.sum(0).max()==1 and int(masks.sum((1,2)).min())>=10
    assert not np.any(hold&masks.any(0))
    print(dict(zip(f,masks.sum((1,2)).tolist())))
    if q.preflight:return
    study=np.clip(np.rint(base+sum(f.values())[...,None]),0,255); changed=(study!=base).any(-1)
    assert not (changed&(hold|~masks.any(0))).any()
    out=Path(q.out);out.mkdir(exist_ok=False)
    asim(study).save(out/'SUPERFICIES_1012_ESTUDIO.png')
    mark=study.copy();mark[changed]=.35*study[changed]+.65*np.array([255,20,20])
    ref=registered(q.reference)
    labels=('ORIGINAL','1011 - CONTROL','1012 - ESTUDIO','ROJO vs 1011','SUPERPOSICION 50%')
    rows=[]
    with (out/'zonas_1012.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(['zone','changed','x_min','y_min','x_max','y_max'])
        for key,m in zip(f,masks):
            yy,xx=np.where(changed&m);assert len(yy)>=10
            l,r,t,b=BOX[key];rows.append((key,l-4,t-4,r+5,b+5))
            writer.writerow([key,len(yy),xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175])
    panels(out/'SUPERFICIES_1012_PIE.jpg',ref,base,study,mark,[('PIE / FOOT',876,175,1310,434)],1,labels)
    panels(out/'SUPERFICIES_1012_RECORTES.jpg',ref,base,study,mark,rows,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':main()
