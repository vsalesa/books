"""One ten-zone study. 999.png 1006.png ORIGINAL.png OUTPUT [--check]
Material anchors are explicit; the reference contributes only to comparisons.
"""
from pathlib import Path
import csv
import sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter,label
from lote_formas_1003 import montage
from lote_mascaras_1006 import domains,ease
from lote_perfiles_1001 import read_ref

# Each corridor follows a physical junction. Samples remain inside the
# chosen study material, not taken from a radius around the failed edge.
SPEC={
 'A3':('x',[(332,1060.7),(337,1062.4),(344,1064.1),(350,1064.3),(356,1065.2),(363,1064.1)],[-5,-2,-.25,1.4,4.2],('A3skin','A3skin','A3edge','A3edge','A3leather')),
 'A4':('x',[(349,1117),(357,1116.2),(364,1114.9),(368,1113.9),(373,1111.7)],[-4.7,-2.5,-.4,1.3,3.8],('A4face','A4face','A4mid','A4mid','A4recv')),
 'A5':('y',[(1061,394),(1065,396.8),(1069,396),(1073,395.6),(1077,391.7)],[-9,-5,-3,-1,1.35],('A5root','A5shade','A5shade','A5mid','A5bed')),
 'B1':('y',[(1110,306),(1113,306.2),(1118,307.1),(1123,309),(1128,310.5),(1133,313.8),(1136,315.2)],[-4.5,-2,-.1,1.8,5],('B1face','B1face','B1mid','B1shade','B1shade')),
 'B4':('y',[(1206,348),(1209,347.4),(1213,346.7),(1216,345),(1218,346.3)],[-7,-3,-1,1.6,6],('B4leather','B4leather','B4lip','B4seat','B4seat')),
 'C2':('y',[(1194,225.4),(1200,227.6),(1205,229.3),(1210,231.7),(1214,232.9),(1218,234)],[-5,-2.4,.4,2.1,5.5],('C2upper','C2face','C2shadow','C2shadow','C2skin')),
 'C3':('x',[(238,1233.5),(242,1232.6),(247,1230.8),(251,1230.3),(254,1229.3),(257,1229),(261,1231)],[-5,-2.7,-.3,2.1,4.5,8],('C3left','C3left','C3front','C3front','C3shadow','C3skin')),
 'C4':('x',[(209,1277.7),(213,1277.8),(217,1276.2),(221,1273.8),(223,1273.4)],[-8,-5,-3.3,-1.7,.1],('C4inside','C4wall','C4wall','C4rim','C4rim')),
 'D4':('y',[(1245,334),(1249,333),(1254,330.9),(1259,329.4),(1264,328.4),(1269,328.7),(1274,328),(1278,328.3)],[-6,-3,-1.6,.5,2.7,5.7],('D4pre','D4shadow','D4shadow','D4mid','D4seat','D4seat')),
}

# Each direct role is (x0,x1,y0,y1, quantile) in 999. Derived roles blend
# bounded seed samples rather than borrowing material from the wrong side.
SAMPLES={
 'A2leather':(1072,1082,284,294,.5),
 'A3skin':(1047,1054,340,353,.62),'A3edge':(1064,1066,341,353,.10),'A3leather':(1072,1077,341,353,.55),
 'A4face':(1107,1110,351,365,.52),'A4recv':(1120,1124,354,365,.42),
 'A5root':(1071,1075,375,383,.45),'A5shade':(1063,1066,383,387,.24),'A5bed':(1064,1072,399,401,.50),
 'B1face':(1115,1128,293,302,.72),'B1shade':(1124,1130,312,315,.33),
 'B4leather':(1204,1208,333,340,.45),'B4seat':(1210,1218,355,358,.50),
 'C2upper':(1202,1210,219,224,.50),'C2face':(1207,1212,220,224,.84),'C2skin':(1205,1214,237,240,.42),
 'C3left':(1224,1226,246,254,.52),'C3front':(1232,1234,256,263,.55),'C3shadow':(1237,1238,256,263,.32),'C3skin':(1242,1245,245,251,.44),
 'C4inside':(1268,1272,205,212,.73),
 'D4pre':(1261,1268,314,321,.34),'D4shadow':(1260,1263,325,328,.16),'D4seat':(1270,1278,332,334,.77),
}

def plan():
    x,y=np.meshgrid(np.arange(876,1310),np.arange(175,434))
    masks={}
    for k,(axis,nodes,stops,roles) in SPEC.items():
        t=np.asarray(nodes,float)
        across,along=(x,y) if axis=='x' else (y,x)
        center=PchipInterpolator(t[:,0],t[:,1])(np.clip(along,t[0,0],t[-1,0]))
        d=across-center
        w=ease((along-t[0,0])/4)*ease((t[-1,0]-along)/4)
        w*=ease((d-stops[0])/2.0)*ease((stops[-1]-d)/1.8)
        if k=='A5': w*=ease((398-y)/.9)
        if k=='B1': w*=ease((np.interp(x,[1110,1113,1118,1123,1128,1133,1136],[312,313,315,317,318,322,323])-y)/1.6)
        if k=='C2': w*=ease((237-y)/1.2)
        if k=='C3': w*=ease((1241-x)/1.5)
        if k=='C4': w*=ease((-d+.1)/1.5) # hard-protect the exterior shoulder
        if k=='D4': w*=ease((np.interp(x,[1245,1254,1264,1274,1278],[340,341,337,333,332])-y)/1.7)
        masks[k]=(d,w)
    # A2 is a silhouette, not a local stroke. It fills only inside the
    # new arc, bridges onto the existing A face, and protects presumed skin.
    t=np.array([(1036,252,258),(1040,246,263),(1045,243,266),(1050,240,269),
                (1056,241.5,271),(1064,242,276),(1070,250,282),(1076,257,286),(1084,278,285)],float)
    upper,root=PchipInterpolator(t[:,0],t[:,1:],axis=0)(np.clip(x,t[0,0],t[-1,0])).transpose(2,0,1)
    w=ease((y-upper+.6)/2)*ease((root-y)/6)
    w*=ease((x-1036)/5)*ease((1084-x)/6)
    w[(x>=1080)&(y<=266)]=0
    masks['A2']=(y-upper,w)
    inherited=domains()
    # Only the measured partial shape of A3 and C4 is assembled from 1006;
    # A5 and B4 retain restricted evidence, never that entire rejected study.
    carry={k:inherited[k][6]>0 for k in ('A3','C4')}
    carry['A5']=(inherited['A5'][6]>0)&(y<398)
    carry['B4']=(inherited['B4'][6]>0)&(x<=1207)
    guards={k:(w>0)|carry.get(k,False) for k,(d,w) in masks.items()}
    cover=sum(guards.values())
    assert cover.max()==1,[(k,int((m&(cover>1)).sum())) for k,m in guards.items()]
    assert not cover[(x>=1249)&(x<=1285)&(y>=256)&(y<=291)].any()
    assert not guards['A5'][y>=398].any()
    return x,y,masks,carry,guards

def main(base,previous,original,out,check=False):
    x,y,masks,carry,guards=plan()
    if check:
        for k,m in sorted(guards.items()):print(k,int(m.sum()))
        return
    old=Image.open(base).convert('RGB'); prior=Image.open(previous).convert('RGB')
    ref=read_ref(original).convert('RGB')
    assert old.size==prior.size==ref.size==(434,259)
    stock=np.asarray(old,dtype=float); prev=np.asarray(prior,dtype=float)
    current=stock.copy()
    for k,m in carry.items():current[m]=prev[m]
    # Mapped tones from confirmed materials, per-channel, with original
    # local variation retained so this is not a blank fill.
    color={}
    for k,(x0,x1,y0,y1,t) in SAMPLES.items():
        c=stock[y0-175:y1-174,x0-876:x1-875]
        color[k]=np.quantile(c.reshape(-1,3),t,axis=0)
    def mix(out,a,b,t):
        color[out]=color[a]*(1-t)+color[b]*t
    mix('A4mid','A4face','A4recv',.52)
    mix('A5mid','A5shade','A5bed',.52)
    mix('B1mid','B1face','B1shade',.33)
    mix('B4lip','B4leather','B4seat',.30)
    color['C2shadow']=color['C2upper']-15
    color['C4wall']=color['C4inside']+38
    color['C4rim']=color['C4inside']+58
    mix('D4mid','D4shadow','D4seat',.47)
    assert np.mean(color['C3front']-color['C3shadow'])>25
    assert np.mean(color['B4seat']-color['B4leather'])>25
    fine=np.clip(stock-gaussian_filter(stock,(1.15,1.15,0)),-13,13)
    for k,(d,w) in masks.items():
        active=w>0
        if k=='A2':
            # Small same-material grain from an identified adjacent leather
            # patch, rather than preserve the blanket as leather grain.
            grain=fine[(284+(y-239)%11)-175,(1072+(x-1038)%11)-876]
            # Continuous turn into the existing drawing's leather at the root.
            face=color['A2leather']-8*ease(d/17)[...,None]+.7*grain
            delta=face-current
        else:
            _,_,stops,roles=SPEC[k]
            interpolation=PchipInterpolator(stops,[color[name] for name in roles],axis=0)
            target=interpolation(np.clip(d,stops[0],stops[-1]))+.72*fine
            delta=target-current
        current[active]+=delta[active]*w[active,None]
    b=np.clip(np.rint(current),0,255).astype(np.uint8)
    changed=np.any(b!=stock,axis=2)
    assert np.all(~changed|np.logical_or.reduce(list(guards.values())))
    stat=[]
    for k,m in sorted(guards.items()):
        g=m&changed; yy,xx=np.where(g); assert len(xx)>12,k
        stat.append((k,len(xx),xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175,label(g,np.ones((3,3)))[1]))
    assert sum(r[1] for r in stat)==changed.sum()
    out=Path(out)
    for d in ('datos','imagenes'):(out/d).mkdir(parents=True,exist_ok=True)
    with (out/'datos/zonas_1007.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(('id','changed_pixels','x_min','y_min','x_max','y_max','components'));writer.writerows(stat)
    with (out/'datos/paleta_1007.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(('role','R','G','B'));writer.writerows((k,*np.round(v,2)) for k,v in sorted(color.items()))
    study=Image.fromarray(b)
    study.save(out/'imagenes/DONANTES_1007_ESTUDIO.png',optimize=True)
    red=b.copy();red[changed]=np.rint(.3*b[changed]+.7*np.array([252,18,24])).astype(np.uint8)
    views=(ref,old,study,Image.fromarray(red),Image.blend(ref,study,.5))
    names=("Original","Control 999","Estudio 1007","Rojo vs 999","Overlay 50%")
    montage(views,[(0,0,434,259)]*5,names,3,(434,259),out/'imagenes/DONANTES_1007_PIE.jpg')
    ims=[]; boxes=[]; groups=[]
    for k,_,x,y,X,Y,_ in stat:
        u=(x+X)//2-876;v=(y+Y)//2-175
        for im,n in zip(views,names):
            ims.append(im);boxes.append((u-30,v-30,u+30,v+30));groups.append(f'{k} {n}')
    montage(ims,boxes,groups,5,(120,120),out/'imagenes/DONANTES_1007_RECORTES.jpg')

if __name__=='__main__':
    args=sys.argv[1:]
    main(*args[:4],check='--check' in args)
