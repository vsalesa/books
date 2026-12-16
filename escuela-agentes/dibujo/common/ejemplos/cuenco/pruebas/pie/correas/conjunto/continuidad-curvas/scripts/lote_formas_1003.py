"""One study, ten disjoint continuous cross-section reconstructions.
Run: python lote_formas_1003.py SELECCION_999_ESTUDIO.png ORIGINAL.png OUTPUT_CASE_DIR
The reference is loaded for comparisons only, never by paint().
Requires Pillow, SciPy, NumPy; lote_perfiles_1001.py stays alongside.
"""
from pathlib import Path
import csv
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

# direction, extent along curve, centerline knots, offsets and designed luma
# section, rectangle. Values are brush targets on the study's palette, not
# reference samples. Soft overlap between adjacent faces is part of each stroke.
RECIPES = {
 "A2": ("v",(1058,1083),[(1058,249),(1063,249),(1068,251),(1073,256),(1078,263),(1083,272)],
        [(-5,194),(-1,187),(1,155),(6,151),(12,147)],(1058,242,1083,280)),
 "A3": ("h",(330,353),[(330,1061.7),(337,1063.8),(346,1066.5),(350,1067),(353,1067)],
        [(-9,181),(-6,168),(-3,145),(0,106),(2,153),(5,151)],(1054,330,1073,353)),
 "A5": ("v",(1064,1074),[(1064,392),(1067,392.8),(1070,393.4),(1074,392.4)],
        [(-6,129),(-4,121),(-2,111),(0,103),(1,106),(3,150),(5,158)],(1064,386,1074,397)),
 "B1": ("v",(1120,1130),[(1120,311.8),(1123,312.6),(1126,313.7),(1130,315.2)],
        [(-7,150),(-4,148),(-2,129),(0,106),(1,110),(3,132),(6,188)],(1120,305,1130,321)),
 "B4": ("v",(1202,1215),[(1202,348.6),(1206,348),(1210,347.2),(1215,346.2)],
        [(-7,102),(-4,91),(-2,85),(0,119),(2,159),(5,169)],(1202,340,1215,352)),
 "C2": ("v",(1202,1217),[(1202,230.5),(1206,231.7),(1211,233.5),(1217,236)],
        [(-7,126),(-4,133),(-2,114),(0,117),(3,148),(6,177),(8,191)],(1202,225,1217,244)),
 "C3": ("h",(223,242),[(223,1239),(227,1238.5),(232,1235.3),(236,1233.3),(242,1231.9)],
        [(-6,112),(-4,108),(-2.8,125),(-1.35,170),(0,191),(1.4,184),(2.8,153),(4.5,118)],(1226,223,1241,242)),
 "C4": ("h",(205,221),[(205,1276),(209,1277.6),(213,1277.8),(216.5,1276.6),(219,1274),(221,1270)],
        [(-13,116),(-7,146),(-2,155),(0,187),(1.5,225),(4,240)],(1264,205,1287,221)),
 "D3": ("h",(298,313),[(298,1277),(302,1277),(307,1276.2),(311,1274.7),(313,1273.7)],
        [(0.8,135),(2.3,146),(4.8,174),(6.7,167),(9,151)],(1274,298,1286,313)),
 "D4": ("v",(1257,1269),[(1257,330.1),(1260,329.4),(1265,328.6),(1269,328.3)],
        [(-6,145),(-3,135),(-1.7,132),(0,146),(2.2,176),(4.3,176),(7,158)],(1257,323,1269,336)),
}

def smooth(a):
    t = np.clip(a,0,1)
    return t*t*(3-2*t)

def blend_window(c, start, end, fade):
    return smooth((c-start)/fade)*smooth((end-c)/fade)

def paint(im):
    x,y=np.meshgrid(np.arange(876,1310,dtype=float),np.arange(175,434,dtype=float))
    luma=np.dot(im,[.299,.587,.114])
    grain=np.clip(luma-gaussian_filter(luma,.95),-9,9)
    patches={}
    for key,(direction,(t0,t1),curve,sections,(x0,y0,x1,y1)) in RECIPES.items():
        t,s=(x,y) if direction=="v" else (y,x)
        knots,positions=np.array(curve).T
        center=PchipInterpolator(knots,positions)(np.clip(t,knots[0],knots[-1]))
        normal=s-center
        offsets,values=np.array(sections).T
        pigment=PchipInterpolator(offsets,values)(np.clip(normal,offsets[0],offsets[-1]))
        fade=1.5 if key in {"A5","C3","B1"} else 2.15
        # Narrow support, one continuously changing section per location.
        # Hard guard coordinates are outer limits; feather opacity before them.
        w=(blend_window(t,t0,t1,fade)*blend_window(normal,offsets[0],offsets[-1],1.2)*
           blend_window(x,x0-.05,x1,1.05)*blend_window(y,y0-.05,y1,1.05))
        # The return of the knot is locked; feather into its intact edge.
        if key=="C3":
            w *= smooth((1241-x)/1.1)
        if key=="D3":
            w *= smooth((normal-1.6)/1.6)
        weights=w[...,None]
        delta=(pigment+.55*grain-luma)[...,None]
        q=np.clip(np.rint(im+delta*weights),0,255).astype(np.uint8)
        patches[key]=(w>0,q)
    assert len(patches)==10
    assert np.max(np.sum([m for m,_ in patches.values()],axis=0))==1,"overlap before drawing"
    rendered=im.copy()
    touched=[]
    for key,(m,q) in patches.items():
        keep=m&np.any(q!=im,axis=2)
        assert keep.sum()>=12,key
        d=RECIPES[key]
        yy,xx=np.where(keep)
        assert np.all((xx+876>=d[4][0])&(xx+876<d[4][2])&(yy+175>=d[4][1])&(yy+175<d[4][3]))
        rendered[keep]=q[keep]
        touched.append((key,keep,int(keep.sum())))
    return rendered,touched

LABELS=("Original","Base 999","Estudio / Study 1003","Rojo / Red vs 999","Superposición / Overlay 50%")
def montage(ims, boxes, names, cols, size, path):
    cw,ch=size
    panel=Image.new("RGB",(cols*(cw+8),(len(boxes)+cols-1)//cols*(ch+21)),"#f4efe6")
    draw=ImageDraw.Draw(panel)
    for i,(im,box,name) in enumerate(zip(ims,boxes,names)):
        x=(i%cols)*(cw+8)+4;y=(i//cols)*(ch+21)+20
        draw.text((x,y-15),name,fill="black")
        panel.paste(im.crop(box).resize((cw,ch),Image.Resampling.BICUBIC),(x,y))
    panel.save(path,quality=87,optimize=True)

def main(base,original,out):
    out=Path(out)
    ref=read_ref(original).convert("RGB")
    old=Image.open(base).convert("RGB")
    assert old.size==ref.size==(434,259)
    source=np.array(old)
    arr,touched=paint(source)
    new=Image.fromarray(arr)
    path=out/"imagenes"
    new.save(path/"FORMAS_1003_ESTUDIO.png",optimize=True)
    mask=np.any(arr!=source,axis=2)
    assert mask.sum()==sum(n for _,_,n in touched)
    rgb=arr.copy();rgb[mask]=np.rint(.3*arr[mask]+.7*np.array([252,18,24])).astype(np.uint8)
    red=Image.fromarray(rgb)
    overlay=Image.blend(ref,new,.5)
    views=(ref,old,new,red,overlay)
    montage(views,[(0,0,434,259)]*5,LABELS,3,(434,259),path/"FORMAS_1003_PIE.jpg")
    # Same scale for every crop and view, no stretch of geometry. Padding provides
    # context outside each guarded region; A2 and D4 use the same crop dimensions.
    ims=[]; boxes=[];names=[]
    for key,_,n in touched:
        x0,y0,x1,y1=RECIPES[key][4]; xc=(x0+x1)//2-876;yc=(y0+y1)//2-175
        for im,label in zip(views,LABELS):
            ims.append(im);boxes.append((xc-21,yc-23,xc+21,yc+23));names.append(f"{key} · {label}")
    montage(ims,boxes,names,5,(126,138),path/"FORMAS_1003_RECORTES.jpg")
    with (out/"datos"/"zonas_1003.csv").open("w",newline="") as stream:
        writer=csv.writer(stream)
        writer.writerow(("id","changed_pixels","x_min","y_min","x_max","y_max"))
        for key,m,n in touched:
            yy,xx=np.where(m)
            writer.writerow((key,n,xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175))

if __name__=="__main__":
    main(*sys.argv[1:])
