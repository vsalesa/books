"""Mapa de geometría F1–F5, no ilustración terminada. python mapa_apoyos_dedos.py original.png."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import CubicSpline
from zipfile import ZipFile
from io import BytesIO

# Distinct perimeter anchors in painter coordinates, from small toe to big toe.
# Last but one node corresponds to cut into the leather pressure plane.
F=[
    (5,[(921,329),(912,331),(900,340),(898,347),(902,352),(910,353),(917,349),(925,338)],(908,352)),
    (4,[(941,339),(929,339),(916,349),(913,359),(916,365),(924,369),(933,366),(940,357),(948,346)],(922,367)),
    (3,[(966,348),(953,347),(940,356),(933,367),(934,374),(941,380),(953,381),(960,377),(966,368),(975,355)],(950,380)),
    (2,[(1000,357),(987,351),(972,358),(961,370),(957,380),(963,387),(974,390),(987,387),(995,378),(1005,364)],(979,389)),
    (1,[(1036,355),(1025,352),(1013,359),(1000,370),(991,381),(993,390),(1003,395),(1017,394),(1028,388),(1035,377),(1041,365)],(1010,394)),
]
ORIGINAL=[(5,1262,474),(4,1278,500),(3,1318,513),(2,1365,519),(1,1409,521)]
BEFORE=[(5,910,351),(4,925,362),(3,949,373),(2,977,384),(1,1009,390)]
BOX=(866,312,1100,417); REF_BOX=(1188,415,1509,559)
COL=['#457776','#8a6135','#a8494f','#4c6789','#674b75']
def spline(points):
    a=np.asarray(points+[points[0]],float)
    t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))]
    return CubicSpline(t,a,bc_type='periodic')(np.linspace(0,t[-1],320))
def proj(data,box,wh):
    return [((x-box[0])*wh[0]/(box[2]-box[0]),(y-box[1])*wh[1]/(box[3]-box[1])) for x,y in data]
def dot(d,x,y,label,f,color):
    d.ellipse((x-3,y-3,x+3,y+3),fill=color,outline='#fff5dd');d.text((x+5,y+1),str(label),font=f,fill=color,stroke_width=1,stroke_fill='#f5ecd7')
def main(ref):
    original=Image.open(ref).convert('RGB')
    with ZipFile('CUENCO_MONTAJE_SEPIA.ora') as z:base=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
    sizes=(382,171);out=Image.new('RGB',(1584,449),'#ece5db');d=ImageDraw.Draw(out)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for k,(label,im,box) in enumerate([('Original · apoyos observados',original,REF_BOX),('Antes · plano receptor',base,BOX),
          ('A · cinco ejes y máscaras',base,BOX),('B · puntas menos proyectadas',base,BOX)]):
        x0=396*k+7
        d.text((x0,7),label,fill='#38291c',font=f)
        image=im.copy();image.thumbnail((382,190));out.paste(image,(x0,35))
        panel=im.crop(box).resize(sizes,Image.Resampling.LANCZOS)
        p=ImageDraw.Draw(panel)
        if k<2:
            data=ORIGINAL if k==0 else BEFORE
            xy=proj([(x,y) for _,x,y in data],box,sizes)
            p.line(xy,fill='#efdd9d',width=2)
            for (i,_,_),(x,y),c in zip(data,xy,COL):dot(p,x,y,i,f,c)
        else:
            layer=Image.new('RGBA',sizes)
            m=ImageDraw.Draw(layer)
            xy=[]
            for (i,pts,anchor),color in zip(F,COL):
                if k==3:
                    # Move only the distal portion, keeping the roots and toe pitch distinct.
                    dy={5:1.6,4:2.5,3:1.8,2:3.2,1:4.7}[i]; end=max(y for _,y in pts)
                    pts=[(x,y-dy*max(0,(y-end+20)/20)**2) for x,y in pts]
                    anchor=(anchor[0],anchor[1]-dy)
                v=proj(spline(pts).tolist(),BOX,sizes)
                m.polygon(v,fill=color+'2f',outline=color+'ff',width=2)
                root=proj([pts[0],anchor],BOX,sizes)
                m.line(root,fill=color+'bf',width=2); xy.append(root[-1])
            panel=Image.alpha_composite(panel.convert('RGBA'),layer).convert('RGB');p=ImageDraw.Draw(panel)
            p.line(xy,fill='#efdd9d',width=2)
            for (i,_,_), (x,y), c in zip(F,xy,COL):dot(p,x,y,i,f,c)
        out.paste(panel,(x0,235))
    d.text((7,421),'Guía de geometría y apoyos, no retoque pintado · 5 = pequeño; 1 = gordo.',fill='#38291c',font=f)
    out.save('DEDOS_MAPA_APOYOS_COMPARATIVA.jpg',quality=92,optimize=True)
    for i,pts,anchor in F:
        outline=spline(pts)
        assert np.all((outline[:,0]>BOX[0])&(outline[:,0]<BOX[2])&(outline[:,1]>BOX[1])&(outline[:,1]<BOX[3]))
        print(i,anchor)
if __name__=='__main__':main(sys.argv[1])
