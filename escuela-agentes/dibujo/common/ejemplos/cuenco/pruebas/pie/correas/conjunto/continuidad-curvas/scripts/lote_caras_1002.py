"""One study with ten non-overlapping material-plane corrections.
python lote_caras_1002.py ORIGINAL.png SELECCION_999_ESTUDIO.png OUT [--plan]
Original is used only for the comparison, never in the candidate.
"""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref

# Each corridor specifies station, centre of the contributing material mask,
# and nominal adjustment. The mask fades to zero before the protected plane.
JOBS={
 'A1':('y',[(921,324,0),(925,323,-25),(930,320,-34),(935,315,-40),(940,312,-41),(945,309,-28),(950,306,0)],(5,5)),
 'A3':('x',[(331,1066,0),(336,1067,24),(342,1067,30),(347,1067,31),(351,1068,22),(354,1068,0)],(3.2,5)),
 'A4':('x',[(354,1114,0),(358,1114,20),(362,1114,27),(366,1112,26),(369,1111,0)],(3.2,1.3)),
 'A5':('y',[(1058,389,0),(1061,389,1),(1066,389,1),(1070,389,1),(1073,391,.85),(1075,392,0)],(6,5)),
 'B1':('y',[(1123,312,0),(1125,313,-17),(1129,314,-20),(1132,315,-21),(1135,316,0)],(2.2,2.4)),
 'C1':('y',[(1143,177,0),(1146,178,-11),(1149,180,-14),(1155,182,-9),(1158,184,-15),(1161,185,-13),(1164,186,-10),(1168,187,0)],(4,2.5)),
 'C2':('y',[(1200,229,0),(1203,230,-23),(1206,230,-32),(1209,230,-36),(1212,231,-29),(1216,233,0)],(4.5,2.3)),
 'C3':('x',[(225,1237,0),(228,1237,.86),(232,1234.5,.9),(236,1232.5,.88),(239,1231.8,.5),(241,1231,0)],(3.2,3.8)),
 'D4':('y',[(1256,334,0),(1259,332,22),(1262,331,25),(1264,330,21),(1267,329,0)],(3,3)),
 'D5':('y',[],(0,0)),
}
DES={
 'A1':'Short arc over toes: recover the broad dark leather wall above the existing lip, not a displacement.',
 'A3':'Recover leather-side midtone next to the big toe without shifting its boundary.',
 'A4':'Integrate the excessive dark groove into leather; keep the receiving skin.',
 'A5':'Connect the leather tab from its body to just above the footbed.',
 'B1':'Connect the visible contact band after A, protect the beginning and the B3 transition.',
 'C1':'Recover the ankle-side penumbra above C without shifting or widening the strap.',
 'C2':'Rebuild the inner leather turn before the knot, protect both the skin and upper edge.',
 'C3':'Rebuild the visible front face, reserve the rear return and the hidden part.',
 'D4':'Continue the intermediate footbed face without adding a bright rim.',
 'D5':'Retract only the outer shallow shoulder of the Achilles shadow.',
}
HOLD={
 'A2':'The bands cross the unresolved bright wedge; materials not separated.',
 'B2':'Retain the measured central arc and width as controls.',
 'B3':'Short homologous run; avoid touching the B1 control.',
 'B4':'Unmatched terminal contact, and the shifted trim failed turn checks.',
 'C4':'Turn constraints failed on held-out stations; retain visible return.',
 'D1':'Keep partial comparison only; the separation from the hanging end is not anchored.',
 'D2':'The lower arc is a control; no new homologous upper join.',
 'D3':'Partial previous result only; skin fold and leather not separated.',
}
BOXES={
 'A1':(919,297,952,340),'A3':(1047,329,1076,356),'A4':(1107,352,1125,371),
 'A5':(1056,379,1078,400),'B1':(1120,304,1137,323),
 'C1':(1140,175,1172,199),'C2':(1197,217,1219,239),
 'C3':(1225,223,1243,243),'D4':(1254,324,1268,340),'D5':(1257,262,1270,273)
}
PROBES={
 'A1':[(925,323),(930,320),(935,315),(940,312)],
 'A3':[(1067,336),(1067,342),(1067,347),(1068,351)],
 'A4':[(1114,358),(1114,362),(1112,366)],
 'A5':[(1063,392),(1067,392),(1071,392)],
 'B1':[(1125,313),(1129,314),(1132,315)],
 'C1':[(1146,178),(1149,180),(1158,184),(1161,185)],
 'C2':[(1203,230),(1206,230),(1209,230),(1212,231)],
 'C3':[(1237,228),(1235,232),(1233,236)],
 'D4':[(1259,332),(1262,331),(1264,330)],
 'D5':[(1261,266),(1262,268),(1263,269)],
}
def ramp(a):
    s=np.clip(a,0,1)
    return s*s*(3-2*s)
def curved(axis,points,w,x,y):
    sta,normal=(x,y) if axis=='y' else (y,x)
    st,c,v=np.array(points,dtype=float).T
    q=np.clip(sta,st[0],st[-1])
    center=PchipInterpolator(st,c)(q)
    value=PchipInterpolator(st,v)(q)
    z=normal-center
    cov=ramp(1-np.abs(z)/np.where(z<0,w[0],w[1]))
    return np.where((sta>st[0])&(sta<st[-1]),cov*value,0.)
def rgbmedian(a,box):
    l,t,r,b=box
    return np.median(a[t-175:b-175,l-876:r-876],axis=(0,1))
def boxmask(x,y,q):
    l,t,r,b=q
    return (x>=l)&(x<r)&(y>=t)&(y<b)
def deltas(a):
    y,x=np.indices(a.shape[:2]); x=x+876;y=y+175; res={}
    for k,(axis,p,w) in JOBS.items():
        if k=='D5':
            center=np.interp(y,[263,265,267,270,272],[1261,1261,1261.8,1263.25,1264])
            wn=np.interp(y,[263,265,269,270,272],[0,16,19,14,0])
            den=np.where(x<center,3.7,3.6)
            f=(y>263)*(y<272)*ramp(1-np.abs(x-center)/den)*wn
        else:f=curved(axis,p,w,x,y)
        f=np.where(boxmask(x,y,BOXES[k]),f,0)
        if k=='A5':
            # Across three contiguous lanes, paint with one coherent leather plane.
            # Keep the footbed from y398 and toe x<=1056 exactly unchanged.
            f=f*ramp((y-382)/3)*ramp((398-y)/2.5)
            donor=rgbmedian(a,(1059,382,1065,387))
            mx=np.array((9.,7.,6.));target=donor-mx
            low=gaussian_filter(a,(1.25,1.25,0))
            v=f[...,None]*np.clip(target-low,-110,16)
        elif k=='C3':
            # Paint continuous front coverage using the front face's own colours,
            # not a displaced donor patch. Leave return x>=1241 and y>=241 intact.
            anchor=rgbmedian(a,(1231,238,1236,242))
            low=gaussian_filter(a,(1.1,1.1,0))
            target=anchor+np.clip((236-y)*1.3,-4,9)[...,None]
            v=f[...,None]*np.clip(target-low,-18,67)
        else:v=np.repeat(f[...,None],3,axis=-1)
        res[k]=v
    return res
def collect(a,im,p):
    x,y=p
    return int(np.median(np.asarray(im.convert('L'))[y-176:y-173,x-877:x-874]))
def crops(imgs,keys,boxes,path,redlabel):
    rowh=142;colw=226
    out=Image.new('RGB',(colw*5,rowh*len(keys)+24),'#f4f0e9')
    g=ImageDraw.Draw(out); ft=ImageFont.truetype('DejaVuSans.ttf',13)
    for i,k in enumerate(keys):
        l,t,r,b=boxes[k]
        factor=min(4,(colw-20)//(r-l),(rowh-23)//(b-t))
        for j,(im,lab) in enumerate(zip(imgs,('Original','Base 999','1002',redlabel,'50% overlay'))):
            g.text((j*colw+8,i*rowh+6),k+'  '+lab,font=ft,fill='black')
            out.paste(im.crop((l-876,t-175,r-876,b-175)).resize(((r-l)*factor,(b-t)*factor),Image.Resampling.NEAREST),(j*colw+8,i*rowh+25))
    out.save(path,quality=78,optimize=True)
def main(ref,base,dest,plan=False):
    d=Path(dest); d.mkdir(exist_ok=True,parents=True)
    b=Image.open(base).convert('RGB'); a=np.array(b,dtype=float)
    assert b.size==(434,259)
    res=deltas(a)
    codes=sorted((*DES,*HOLD))
    assert len(DES)==10 and len(codes)==18 and set(DES).isdisjoint(HOLD)
    masks={k:np.any(np.round(np.clip(a+v,0,255))!=a,axis=-1) for k,v in res.items()}
    active=np.sum(list(masks.values()),axis=0)
    assert np.max(active)==1 and all(np.any(m) for m in masks.values())
    with (d/'plan_1002.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(('id','included','reason','bound_x0','bound_y0','bound_x1_exclusive','bound_y1_exclusive','support_pixels'))
        for k in codes:
            w.writerow((k,'yes',DES[k],*BOXES[k],int(masks[k].sum())) if k in DES else (k,'no',HOLD[k],'','','','',0))
    if plan:return
    q=np.uint8(np.round(np.clip(a+sum(res.values()),0,255)))
    changed=np.any(q!=a,axis=-1)
    assert np.array_equal(changed,active!=0)
    c=Image.fromarray(q)
    c.save(d/'CARAS_1002_ESTUDIO.png',optimize=True)
    o=read_ref(ref)
    red=np.array(b);red[changed]=(220,28,40);red=Image.fromarray(red)
    blend=Image.blend(o,c,.5)
    with (d/'cotejo_1002.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(('id','x','y','ref_3x3','base_3x3','study_3x3','delta_study_minus_base'))
        for k,pts in PROBES.items():
            for p in pts:
                vals=[collect(a,i,p) for i in (o,b,c)]
                w.writerow((k,*p,*vals,vals[2]-vals[1]))
    W,H=b.size; g=Image.new('RGB',(3*(W+8),2*(H+30)),'#f4f0e9');dr=ImageDraw.Draw(g);ft=ImageFont.truetype('DejaVuSans.ttf',15)
    for i,(label,img) in enumerate((('Original',o),('Base 999',b),('1002',c),('Rojo / Red vs 999',red),('Superposición / Overlay 50%',blend))):
        x=(i%3)*(W+8);y=(i//3)*(H+30)
        dr.text((x+4,y+4),label,font=ft,fill='black');g.paste(img,(x+4,y+24))
    g.save(d/'CARAS_1002_PIE.jpg',quality=78,optimize=True)
    crops((o,b,c,red,blend),sorted(DES),BOXES,d/'CARAS_1002_RECORTES.jpg','Red vs 999')
    print(f'{changed.sum()} pixels; {len(DES)} distinct zones; no overlaps')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('original');parser.add_argument('base');parser.add_argument('out');parser.add_argument('--plan',action='store_true')
    a=parser.parse_args();main(a.original,a.base,a.out,a.plan)
