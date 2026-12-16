"""One study with ten joins. Run: python lote_empalmes_1004.py 999.png 1003.png ORIGINAL.png CASE_DIR
999 supplies the original silhouette for C4; 1003 is the study control, not retained.
Reference contributes only registered comparisons and diagnostic preflight.
Dependencies: Pillow, NumPy, SciPy, lote_perfiles_1001.py, lote_formas_1003.py.
"""
from pathlib import Path
import csv
import sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter, map_coordinates
from lote_perfiles_1001 import read_ref
from lote_formas_1003 import montage

# Compact elliptical offsets (x, y, tangent radius, normal radius, signed value).
# Overlapping control weights within each join are normalized, not summed as coats.
POINTS = {
 "A2": [(1061,262,4,8,-66),(1065,265,4.7,8,-83),(1070,267,5.5,9,-87),(1074,271,5.2,9,-72),(1078,272,4.4,8,-48),(1080,275,2.7,6,-36)],
 "A3": [(1057.5,344,3.8,8,-16),(1058,349,3.9,8,-23),(1058.8,350,2.7,6,-17),
        (1062.5,346,2.7,8,-13),(1070.5,348,2.8,7,10)],
 "A5": [(1065.8,392,4.7,4.6,22),(1066.8,394,4.7,3.2,20),(1065,390,3.4,3.9,13)],
 "B1": [(1121,306,5.8,3.4,17),(1125,307,5.5,3.7,19),(1128,308.7,5.3,4,15),(1130,310,4.3,3.5,8),
        (1124,311,5.7,2.9,-19),(1128,313,5.9,3.2,-16)],
 "B4": [(1199.8,348.6,4.4,3.4,20),(1202.6,348.6,4.9,3.7,24),
        (1204.3,344,4.4,3.3,-9)],
 "C2": [(1206.5,228.7,4.4,3.8,14),(1210,229.9,5.4,4.1,15),(1207,232,4.9,2.7,-23),
        (1210.7,233,5.4,2.9,-25),(1210,236.5,5.5,4.4,22)],
 "C3": [(1231,242.0,3.6,4.8,17),(1230.7,244.5,3.2,4.8,12),(1230.6,246.3,2.8,3.9,7),
        (1235.3,243.3,3.6,4.9,-20),(1235.1,244.7,3.2,4.3,-16),(1233.2,239.7,3.3,4.6,-7)],
 "D4": [(1256.2,330.4,5.5,2.8,12),(1258,331,4.8,2.8,21),(1255.5,331.5,4.5,2.5,7)],
 "D5": [(1259.3,266.4,5.3,3.2,13),(1261.6,267.6,5.4,4.3,17),(1263.1,269.4,4.5,3.2,14)],
}
# Each support tapers before protected coordinates, including those from adjacent joins.
GUARDS={
 "A2":(1057,242,1083,283),"A3":(1054,336,1073,357),"A5":(1061,387,1072,397),
 "B1":(1117,302,1136,316),"B4":(1194,340,1208,352),"C2":(1202,224,1215,240),
 "C3":(1225,236,1241,250),"C4":(1262,216,1287,236),"D4":(1251,328,1260,334),
 "D5":(1254,263,1269,272),
}
def smooth(v):
    u=np.clip(v,0,1)
    return u*u*(3-2*u)

def guard(x,y,k):
    x0,y0,x1,y1=GUARDS[k]
    return (smooth((x-x0)/2.8)*smooth((x1-x)/2.8)*
            smooth((y-y0)/2.8)*smooth((y1-y)/2.8))

def paint(stock, control, ref):
    x,y=np.meshgrid(np.arange(876,1310,dtype=float),np.arange(175,434,dtype=float))
    # C4 preflight: the foreground maximum in the reference remains on one
    # exterior branch over y222–226 (outside the knot); before y236 the control
    # branch approaches it. Explicitly exclude the branch swap below.
    def branch(a,yy):
        g=np.gradient(gaussian_filter(np.dot(a,[.299,.587,.114]),1),axis=1)[yy-175,1267-876:1284-876]
        return 1267+int(np.argmax(g)),float(max(g))
    pre=[(yy,*branch(ref,yy),*branch(stock,yy)) for yy in (222,223,224,225,226,228,234,235)]
    assert all(1272<=a<=(1276 if yy<=228 else 1277) and s>15 for yy,a,s,_,_ in pre)
    assert all(abs(a-b)<=5 for yy,a,_,b,_ in pre if yy>=234)
    patches={}
    for k,controls in POINTS.items():
        w=[]; d=[]
        for xx,yy,rx,ry,delta in controls:
            r=np.sqrt(((x-xx)/rx)**2+((y-yy)/ry)**2)
            v=np.maximum(1-r,0)**4*(4*r+1)
            w.append(v);d.append(v*delta)
        s=np.sum(w,axis=0)
        # Rooted field, with finite reach and zero tangent at its boundary.
        # Zero is an explicit competing control where evidence is weak.
        change=np.sum(d,axis=0)/(s+.11)*smooth(s/.27)*guard(x,y,k)
        patches[k]=(change!=0,np.clip(np.rint(control+change[...,None]),0,255).astype(np.uint8))
    # C4: rebuild the exterior from the same material in 999, with a continuous
    # bridge following its own stable exterior into the unchanged lower cord.
    # No vertical shift, no synthetic color profile and no source reference pixels.
    t=np.array([216,218,221,224,227,230,233,235,236],dtype=float)
    a=np.array([1268,1266,1266,1267,1268,1269,1271,1273,1273],dtype=float)
    b=np.array([1276.6,1276,1274.8,1273.7,1273.1,1273,1273.2,1273.2,1273],dtype=float)
    base_edge=PchipInterpolator(t,a)(np.clip(y,t[0],t[-1]))
    want=PchipInterpolator(t,b)(np.clip(y,t[0],t[-1]))
    span=np.maximum(want-1262,1)
    u=np.clip((x-1262)/span,0,1)
    srcx=x-(want-base_edge)*smooth(u)
    coords=(y-175,srcx-876)
    donor=np.stack([map_coordinates(stock[...,k],coords,order=1,mode="nearest") for k in range(3)],axis=-1)
    w=guard(x,y,"C4")*smooth((x-1262)/2.0)
    # The validated upper crest is matched first; taper before unchanged lace.
    q=np.clip(np.rint(control+(donor-control)*w[...,None]),0,255).astype(np.uint8)
    patches["C4"]=(w>0,q)
    assert len(patches)==10
    assert np.max(np.sum([m for m,_ in patches.values()],axis=0))==1
    rendered=control.copy(); touched=[]
    for k,(m,q) in sorted(patches.items()):
        changed=m&np.any(q!=control,axis=2)
        assert changed.sum()>=12,k
        rendered[changed]=q[changed];touched.append((k,changed))
    assert np.any(rendered!=control,axis=2).sum()==sum(m.sum() for _,m in touched)
    return rendered,touched,pre

def main(base,trial,original,out):
    out=Path(out)
    ref=read_ref(original).convert("RGB")
    s=Image.open(base).convert("RGB"); old=Image.open(trial).convert("RGB")
    assert s.size==old.size==ref.size==(434,259)
    # Float arrays avoid wrapping channel differences.
    arr,masks,pre=paint(np.asarray(s,dtype=float),np.asarray(old,dtype=float),np.asarray(ref,dtype=float))
    arr=arr.astype(np.uint8);new=Image.fromarray(arr)
    path=out/"imagenes"; new.save(path/"EMPALMES_1004_ESTUDIO.png",optimize=True)
    red=arr.copy();changed=np.any(arr!=np.asarray(old),axis=2)
    red[changed]=np.rint(.3*arr[changed]+.7*np.array([252,18,24])).astype(np.uint8)
    views=(ref,old,new,Image.fromarray(red),Image.blend(ref,new,.5))
    labels=("Original","Control 1003","Estudio / Study 1004","Rojo / Red vs 1003","Overlay 50%")
    montage(views,[(0,0,434,259)]*5,labels,3,(434,259),path/"EMPALMES_1004_PIE.jpg")
    ims=[];boxes=[];names=[]
    for k,_ in masks:
        x0,y0,x1,y1=GUARDS[k];xc=(x0+x1)//2-876;yc=(y0+y1)//2-175
        for im,label in zip(views,labels):
            ims.append(im);boxes.append((xc-21,yc-23,xc+21,yc+23));names.append(f"{k} · {label}")
    montage(ims,boxes,names,5,(126,138),path/"EMPALMES_1004_RECORTES.jpg")
    with (out/"datos"/"zonas_1004.csv").open("w",newline="") as stream:
        writer=csv.writer(stream);writer.writerow(("id","changed_pixels","x_min","y_min","x_max","y_max"))
        for k,m in masks:
            yy,xx=np.where(m);writer.writerow((k,int(m.sum()),xx.min()+876,yy.min()+175,xx.max()+876,yy.max()+175))
    with (out/"datos"/"preflight_c4_1004.csv").open("w",newline="") as stream:
        writer=csv.writer(stream);writer.writerow(("y","reference_x","reference_gradient","999_x","999_gradient"))
        writer.writerows((y,x,round(g,2),z,round(q,2)) for y,x,g,z,q in pre)
if __name__=="__main__":
    main(*sys.argv[1:])
