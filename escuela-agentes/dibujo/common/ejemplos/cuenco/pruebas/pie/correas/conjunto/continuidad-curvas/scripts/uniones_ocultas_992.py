"""Measure contrast across manually annotated, visible branch hypotheses.
Usage: python uniones_ocultas_992.py ORIGINAL.png ENCAJES_992_ESTUDIO.png OUTPUT
No endpoints or material labels are inferred by a gradient peak.
"""
from pathlib import Path
import csv
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates

# Paths are diagnostic annotations, not measured contours; each starts at an
# approximate contact and runs away from it. 0=start of continuing boundary,
# 1=other direction, 2=branch that meets it. None means a branch was not traced.
S={
 'A2':((1016,235,1092,293),
    (((1058,246),(1049,241),(1040,242)),((1058,246),(1069,255),(1082,272)),None),
    (((1051,262),(1042,262),(1032,263)),((1051,262),(1066,269),(1078,279)),None)),
 'B1':((1079,270,1127,323),
    (((1109,305),(1104,296),(1096,285)),((1109,305),(1113,313),(1117,321)),((1109,305),(1116,307),(1124,312))),
    (((1106,305),(1097,300),(1091,293)),((1106,305),(1113,313),(1116,322)),((1106,305),(1115,306),(1124,309)))),
 'C3-C4':((1225,193,1286,245),
    (((1256,218),(1265,214),(1276,211)),((1256,218),(1255,226),(1248,234)),((1256,218),(1248,211),(1240,210))),
    (((1258,218),(1265,215),(1271,211)),((1258,218),(1254,228),(1249,233)),((1258,218),(1247,215),(1241,217)))),
 'D1':((1249,225,1298,280),
    (((1283,251),(1280,239),(1274,229)),((1283,251),(1290,262),(1294,276)),None),
    (((1277,246),(1272,236),(1265,228)),((1277,246),(1283,256),(1291,274)),((1277,246),(1271,239),(1266,234)))),
}
COL=['#29dcf0','#69fb9b','#ffc337']
FRACTIONS=(.22,.42,.65,.82)
def samples(path,img):
    p=np.asarray(path,dtype=float); lengths=np.linalg.norm(np.diff(p,axis=0),axis=1)
    s=np.r_[0,np.cumsum(lengths)]
    for frac in FRACTIONS:
        t=frac*s[-1];i=min(np.searchsorted(s,t,side='right')-1,len(lengths)-1)
        tangent=(p[i+1]-p[i])/lengths[i]; normal=np.array([-tangent[1],tangent[0]])
        c=p[i]+(t-s[i])*tangent
        vals=[]
        for scale in (2.,3.):
            sides=[]
            for sign in (-1,1):
                q=np.array([c+sign*(scale+u)*normal+v*tangent for u in (-.6,0,.6) for v in (-1,0,1)])
                sides.append(float(np.median(map_coordinates(img,(q[:,1]-175,q[:,0]-876),order=1))))
            vals.append(sides[1]-sides[0])
        yield c, frac,*vals

def run(ref,study,dest):
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
    b=Image.open(study).convert('RGB');assert b.size==(434,259)
    y,x=np.indices((259,434),dtype=float)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    xy=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],-1))
    canvas=Image.new('RGB',(1010,1038),'#f4f0e9')
    d=ImageDraw.Draw(canvas);f=ImageFont.truetype('DejaVuSans.ttf',14)
    d.text((9,8),'Branch hypotheses: cyan/green continue; gold may terminate. Dots = consistent contrast at 2 and 3 px.',font=f,fill='#232323')
    with (dest/'uniones_ocultas_992.csv').open('w',newline='') as fp:
        w=csv.writer(fp);w.writerow(['id','image','branch','fraction','x','y','contrast_2px','contrast_3px','same_sign_and_8_or_more'])
        for ix,(key,(box,*routes)) in enumerate(S.items()):
            l,t,r,bot=box
            basey=32+ix*251
            for j,(im,polys) in enumerate(zip((o,b),routes)):
                gray=np.asarray(im.convert('L'),dtype=float)
                plain=im.crop((l-876,t-175,r-876,bot-175)).resize(((r-l)*3,(bot-t)*3),Image.Resampling.NEAREST)
                marked=plain.copy();dr=ImageDraw.Draw(marked)
                for k,poly in enumerate(polys):
                    if poly is None:continue
                    transform=lambda xy:((xy[0]-l)*3,(xy[1]-t)*3)
                    dr.line([transform(p) for p in poly],fill=COL[k],width=1)
                    for (xx,yy),u,a,z in samples(poly,gray):
                        ok=min(abs(a),abs(z))>=8 and a*z>0
                        w.writerow([key,('original','992')[j],k,u,round(xx,2),round(yy,2),round(a,2),round(z,2),int(ok)])
                        ux,uy=transform((xx,yy))
                        if ok:dr.ellipse((ux-2,uy-2,ux+2,uy+2),fill=COL[k])
                        else:dr.ellipse((ux-2,uy-2,ux+2,uy+2),outline='white')
                for i,z in enumerate((plain,marked)):
                    xx=8+j*500+i*250
                    d.text((xx,basey),key+' '+('Original','992')[j]+(' clean',' hypothesis')[i],font=f,fill='#232323')
                    canvas.paste(z,(xx,basey+22))
    canvas.save(dest/'UNIONES_OCULTAS_992.jpg',quality=84)
if __name__=='__main__':run(*sys.argv[1:])
