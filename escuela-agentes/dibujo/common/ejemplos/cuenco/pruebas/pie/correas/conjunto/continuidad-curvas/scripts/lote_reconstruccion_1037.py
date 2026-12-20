"""One ten-edit reconstruction. Reference pixels are used only for the comparison."""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.special import expit
from lote_planos_1015 import X,Y,ease,asim,registered,lum
from lote_siluetas_1017 import sheet
from verificar_controles_pos1035 import MASKS
from anclas_reconstruccion_pos1036 import derivative

def tween(p,ks,v):
    return PchipInterpolator(ks,v)(np.clip(p,ks[0],ks[-1]))

def length(p,ks,pad):
    return ease((p-ks[0]+pad)/pad)*ease((ks[-1]+pad-p)/pad)

def tube(q,c,flat,fade):
    return ease((flat+fade-abs(q-c))/fade)

def shift_step(axis,ks,src,dst,amplitude,old_width,new_width,pad,flat,fade):
    p,q=(X,Y) if axis=='x' else (Y,X)
    s,t=tween(p,ks,src),tween(p,ks,dst)
    w=length(p,ks,pad)*tube(q,(s+t)/2,flat,fade)
    return w*tween(p,ks,amplitude)*(expit((q-t)/new_width)-expit((q-s)/old_width))

def strip(axis,ks,left,right,levels,width,pad,flat=3,fade=4):
    p,q=(X,Y) if axis=='x' else (Y,X)
    l,r=tween(p,ks,left),tween(p,ks,right)
    return length(p,ks,pad)*tube(q,(l+r)/2,flat,fade)*tween(p,ks,levels)*(expit((q-l)/width)-expit((q-r)/width))

def edits():
    f={}
    # Substitute a tapered ramp at the mapped contact; never brighten the ridge above it.
    f['A1']=shift_step('x',[1018,1020,1022,1026,1028],[301.5,302.5,302.5,303.5,303.5],
        [299.5,298.5,298.5,298,297.5],[60,68,72,65,58],.82,1.52,7,5,7)
    # Visible insertion only: a local ridge with two sign changes.
    f['A2']=strip('y',[299,301,302,303,305],[1100,1103.5,1103.5,1104.5,1104.5],
        [1105.5,1106.5,1107,1107.5,1108.5],[12,24,29,30,26],.8,4)
    # Dark fold of A3: no transported skin.
    f['A3']=strip('y',[337,340,343,346,349,352],[1062.5,1061.5,1063.5,1064.5,1064.5,1064.5],
        [1066.5,1066.5,1068.5,1068.5,1069.5,1069.5],[-13,-16,-23,-29,-24,-21],.95,6)
    # Taper by row according to the receiving leather instead of creating a horizontal ledge.
    f['A4']=shift_step('y',[337,339,341,342,344,346],[1110.5,1111.5,1112.5,1113.5,1114.5,1114.5],
        [1115,1119,1119.5,1119.5,1119.5,1120.5],[38,54,67,70,61,40],.9,1.5,5,5,6)
    f['A4']*=ease((353-Y-.23*(X-1115))/4)
    # Oblique shoulder; dark fall fades away upstream of the foot contact.
    f['A5']=strip('y',[365,367,369,371,373,375],[1136.5,1132.5,1128.5,1124.5,1123.5,1121.5],
        [1142,1142,1137.5,1132.5,1130.5,1125.5],[-16,-19,-20,-16,-9,-5],1.2,3,5,5)
    # B3: soften the false hard drop; keep the untouched gap and sole below.
    f['B3']=strip('x',[1152,1154,1156,1158,1160],[341,340.5,339.5,338.5,338.5],
        [346,345,344.5,343,343],[8,12,22,25,15],1.2,4,3,5)
    # B4: re-form the shoulder and its fall on the same material plane, well above the sole.
    f['B4']=strip('x',[1205,1207,1209,1211,1213,1215],[348,347.5,347,346.5,346.5,346],
        [354.5,354.5,353.5,353.5,352.5,351.5],[19,27,34,32,28,17],1.16,4,4,5)
    f['B4']*=ease((360-Y)/3)
    f['C4']=shift_step('y',[185,187,189,191,195,199],[1258.5,1259.5,1260,1260.5,1261.5,1260.5],
        [1262.5,1262.5,1263,1263.5,1263.5,1263],[ -42,-45,-48,-56,-46,-22],1.16,1.10,5,4,3)
    f['C4']*=ease((1267-X)/2)
    # Internal heel turn only: do not chase the competing outer rise.
    f['D1']=strip('y',[243,245,247,249,251,253],[1268.5,1269.5,1269.5,1270.5,1270.5,1271.5],
        [1274,1275,1276,1276.5,1276.5,1277],[-8,-15,-15,-7,-13,-10],1.3,4)
    f['D1']*=ease((1278-X)/3)*ease((X-1266)/2)*ease((255-Y)/2)
    f['D3']=shift_step('y',[287,289,291],[1272,1272.5,1273.5],[1276,1277,1276.5],
        [-27,-37,-39],1.25,1.25,2,3,4)
    f['D3']*=ease((1281-X)/2)*ease((Y-286)/2)
    return {k:np.rint(a) for k,a in f.items()}

MEAS={
 'A1':('x',1022,294,306,1),'A2':('y',302,1098,1112,1),'A3':('y',346,1054,1067,-1),
 'A4':('y',342,1108,1124,1),'A5':('y',369,1123,1144,1),'B3':('x',1158,335,342,-1),
 'B4':('x',1209,344,351,1),'C4':('y',187,1255,1266,-1),'D1':('y',247,1266,1274,-1),
 'D3':('y',289,1269,1282,-1),
}

def run(original,retained,out):
    base=np.array(Image.open(retained).convert('RGB'),float)
    fields=edits()
    assert len(fields)==10
    masks=np.stack([m!=0 for m in fields.values()])
    assert masks.sum(axis=0).max()==1
    future=np.clip(base+sum(fields.values())[...,None],0,255)
    changed=(future!=base).any(axis=2)
    outside_c4=(Y>=180)&(Y<=204)&(X>=1267)
    assert not changed[outside_c4].any()
    assert all(not changed[m].any() for m in MASKS.values())
    ref=registered(original)
    red=future.copy()
    red[changed]=red[changed]*.33+np.array([255,20,20])*.67
    images=[ref,base,future,red,(ref+future)*.5]
    labels=['ORIGINAL','992 RETENIDA','1037 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    out=Path(out);out.mkdir()
    asim(future).save(out/'CARAS_1037_ESTUDIO.png',optimize=True)
    boxes=[]
    with (out/'caras_1037.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['zone','changed_pixels','station','axis','sigma','ref_peak','ref_gradient','992_peak','992_gradient','1037_peak','1037_gradient'])
        for key,m in zip(fields,masks):
            j,i=np.where(m&changed);assert i.size
            axis,st,lo,hi,sign=MEAS[key]
            for s in (.8,1.4):
                z=[]
                for image in images[:3]:
                    v=derivative(lum(image),axis,st,lo,hi,s)
                    n=int(np.argmax(sign*v))
                    z += [lo+n+.5,f'{v[n]:.3f}']
                w.writerow([key,i.size,st,axis,s,*z])
            boxes.append((key,i.min()+871,j.min()+170,min(i.max()+882,1310),min(j.max()+181,434)))
    sheet(out/'CARAS_1037_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(out/'CARAS_1037_RECORTES.jpg',images,boxes,3,labels)
    print(int(changed.sum()))
if __name__=='__main__':run(*sys.argv[1:])
