"""One ten-zone study using material ownership. 999.png ORIGINAL.png OUT [--check]
Mask geometry is traceable to REVISION_1005. No reference pixels are painted.
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter, label
from lote_formas_1003 import montage
from lote_perfiles_1001 import read_ref

# axis normal to material order, (along, old boundary, new boundary),
# maximum rebuild beyond old↔new, far-seed depth, edge diffusion.
# C3 encodes paired boundaries of only the FRONT cord face.
SHAPES={
 'A2':('y',[(1036,252,252),(1040,257,246),(1045,260,243),(1050,262,240),
            (1056,261,241.5),(1064,266,242),(1070,267,250),(1076,275,257),(1085,278,278)],5.4,8.5,1.15),
 'A3':('x',[(327,1054.5,1054.5),(331,1055.4,1060.7),(337,1058.2,1062.4),
            (344,1060,1064.1),(350,1061,1064.3),(356,1060.7,1065.2),(362,1059.2,1064.1),(367,1058.8,1058.8)],4.7,7.4,1.05),
 'A4':('x',[(347,1117,1117),(352,1117,1117),(358,1116.2,1116.2),(364,1114.9,1115.7),
            (368,1113.9,1115.0),(372,1112,1113.2),(376,1110.4,1110.4)],3.8,5.1,1.95),
 'A5':('y',[(1059,391,391),(1063,390,396),(1066,390,396.8),(1069,389,396),
            (1072,388,396),(1075,388,393),(1078,388,388)],3.3,4.9,1.0),
 'B1':('y',[(1109,308,308),(1113,308.5,306.2),(1118,309.5,307.1),
            (1123,307.5,309),(1128,306,310.5),(1133,307.5,313.8),(1136,311,311)],2.5,4.4,.85),
 'B4':('y',[(1188,355,355),(1193,354,350),(1199,353,348.6),(1204,352,348.2),
            (1209,352,347.4),(1213,352,346.7),(1218,346.3,346.3)],4.2,7.0,1.2),
 'C2':('y',[(1191,225,225),(1195,224.8,225.4),(1200,226.6,227.6),
            (1205,226.6,229.3),(1210,227,231.7),(1215,230,233.1),(1219,232.3,232.3)],3.1,4.7,.95),
 'C3':('x',[(237,1231.4,1237.8,1231.4,1237.8),(241,1231,1237.8,1230.4,1236.9),
            (245,1230.4,1237,1229.3,1235.6),(250,1230.6,1236.7,1228.1,1233.5),
            (254,1230.5,1237,1227.5,1232.7),(257,1230.4,1236.7,1227.4,1233),(262,1230.4,1236.5,1230.4,1236.5)],3.1,4.3,.82),
 'C4':('x',[(204,1277.1,1277.1),(208,1275.8,1277.5),(213,1272,1277.8),
            (217,1267.6,1276.2),(221,1266,1273.8),(225,1267.1,1273.3),
            (229,1269,1274.2),(233,1271.6,1275),(237,1274.8,1274.8)],4.2,6.6,.95),
 'D4':('y',[(1244,336,336),(1249,336,333),(1254,334.5,330.9),(1259,332,329.4),
            (1264,331,328.4),(1269,330,328.7),(1274,329.5,328),(1279,329,329)],3.5,5.2,1.0),
}

def ease(z):
    t=np.clip(z,0,1)
    return t*t*(3-2*t)

def domains():
    y,x=np.meshgrid(np.arange(175,434),np.arange(876,1310),indexing='ij')
    regions={}
    for k,(axis,nodes,reach,seed_reach,blur) in SHAPES.items():
        t=np.asarray(nodes,float)
        across,along=(x,y) if axis=='x' else (y,x)
        guides=PchipInterpolator(t[:,0],t[:,1:],axis=0)
        alongc=np.clip(along,t[0,0],t[-1,0])
        paths=guides(alongc)
        if k=='C3':
            old=paths[...,:2]; new=paths[...,2:]
        else:
            old=paths[...,:1]; new=paths[...,1:]
        motion=(np.minimum(old[...,0],new[...,0]),np.maximum(old[...,-1],new[...,-1]))
        inside=(along>t[0,0])&(along<t[-1,0])
        dist=np.maximum(motion[0]-across,across-motion[1])
        w=ease((reach-dist)/reach)*ease((along-t[0,0])/4)*ease((t[-1,0]-along)/4)
        # Keep the existing B1 skin contact; exclude the cord returning right
        # of C3, soles and the adjacent zones on the same strap.
        if k=='B1': w*=ease((np.interp(along,[1109,1113,1118,1123,1128,1133,1136],[312,313,315,317,318,322,323])-across)/1.8)
        if k=='C2': w*=ease((1219-along)/2)
        if k=='C3': w*=ease((1241-across)/2)
        if k=='A5': w*=ease((399-across)/1.15)
        if k=='D4': w*=ease((np.interp(along,[1244,1254,1264,1274,1279],[342,342,338.3,333.4,333])-across)/2)
        w*=inside
        # The two A regions are evaluated with separate contacts and must
        # never share any changed pixel.
        assert (w>0).sum()>20,k
        if k=='C3':
            assert np.min(np.diff(old,axis=-1))>4.5 and np.min(np.diff(new,axis=-1))>4.5
        regions[k]=(across,along,t,old,new,dist,w,seed_reach,blur)
    coverage=np.sum([z[6]>0 for z in regions.values()],axis=0)
    assert np.max(coverage)==1,[(k,int(((z[6]>0)&(coverage>1)).sum())) for k,z in regions.items()]
    protected=(x>=1249)&(x<=1285)&(y>=256)&(y<=291)
    assert not coverage[protected].any(), 'D5 is unmodified'
    return regions

def paint(src,regions):
    a=src.astype(float)
    smooth=gaussian_filter(a,(.8,.8,0))
    tooth=np.clip(a-smooth,-10,10)
    final=src.copy()
    for k,(across,along,t,old,new,dist,w,seed_reach,blur) in regions.items():
        sel=w>0
        # Fit each layer only from its own intact seeds. The old silhouette
        # strip contributes to no layer, so stale dark edges cannot reappear.
        if k=='C3':
            # Narrow but preserve the front cord pigment (not the branch at right).
            kernels=[(across<=old[...,0]-2)&(across>=old[...,0]-seed_reach),
                     (across>=old[...,0]+1.2)&(across<=old[...,1]-1.2),
                     (across>=old[...,1]+1.8)&(across<=old[...,1]+seed_reach)]
        else:
            kernels=[(across<=old[...,0]-2)&(across>=old[...,0]-seed_reach),
                     (across>=old[...,0]+2)&(across<=old[...,0]+seed_reach)]
        sigma=(5.0,5.0) if k=="A2" else (3.8,3.8)
        deposits=[]
        for good in kernels:
            good=good&(along>=t[0,0]-2)&(along<=t[-1,0]+2)
            norm=gaussian_filter(good.astype(float),sigma,truncate=7.0)
            assert np.min(norm[sel])>1e-12,k
            sums=gaussian_filter(a*good[...,None],(*sigma,0),truncate=7.0)
            deposits.append(sums/np.maximum(norm[...,None],1e-13))
        # Compose new ownership at the measured boundary, with one antialiased edge.
        n=ease(.5+(across-new[...,0])/(2*blur))
        rebuilt=deposits[0]*(1-n[...,None])+deposits[1]*n[...,None]
        if k=='C3':
            r=ease(.5+(across-new[...,1])/(2*blur))
            rebuilt=rebuilt*(1-r[...,None])+deposits[2]*r[...,None]
        after=a+(rebuilt+.55*tooth-a)*w[...,None]
        final[sel]=np.clip(np.rint(after[sel]),0,255).astype(np.uint8)
    return final

def main(base,original,out,check=False):
    regs=domains()
    if check:
        for k,r in regs.items():
            yy,xx=np.where(r[6]>0)
            print(k,len(xx),xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175)
        return
    old=Image.open(base).convert('RGB')
    ref=read_ref(original).convert('RGB')
    assert old.size==ref.size==(434,259)
    src=np.asarray(old)
    a=paint(src,regs)
    changed=np.any(a!=src,axis=2)
    assert changed.sum()>=600
    out=Path(out)
    for p in (out/'imagenes',out/'datos'):p.mkdir(parents=True,exist_ok=True)
    stats=[]
    for k,r in regs.items():
        m=(r[6]>0)&changed
        yy,xx=np.where(m)
        assert len(xx)>12,k
        stats.append((k,len(xx),xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175,label(m,np.ones((3,3)))[1]))
    assert sum(row[1] for row in stats)==int(changed.sum())
    with (out/'datos'/'zonas_1006.csv').open('w',newline='') as stream:
        writer=csv.writer(stream);writer.writerow(('id','changed_pixels','x_min','y_min','x_max','y_max','components'));writer.writerows(stats)
    new=Image.fromarray(a)
    new.save(out/'imagenes'/'MATERIALES_1006_ESTUDIO.png',optimize=True)
    red=a.copy();red[changed]=np.rint(.3*a[changed]+.7*np.array([252,18,24])).astype(np.uint8)
    views=(ref,old,new,Image.fromarray(red),Image.blend(ref,new,.5))
    names=("Original","Control 999","Estudio 1006","Rojo vs 999","Overlay 50%")
    montage(views,[(0,0,434,259)]*5,names,3,(434,259),out/'imagenes'/'MATERIALES_1006_PIE.jpg')
    ims=[]; boxes=[]; groups=[]
    for k,_,x,y,X,Y,_ in stats:
        u=(x+X)//2-876;v=(y+Y)//2-175
        for im,n in zip(views,names):
            ims.append(im);boxes.append((u-30,v-30,u+30,v+30));groups.append(f'{k} {n}')
    montage(ims,boxes,groups,5,(120,120),out/'imagenes'/'MATERIALES_1006_RECORTES.jpg')

if __name__=='__main__':
    args=sys.argv[1:]
    main(*args[:3],check='--check' in args)
