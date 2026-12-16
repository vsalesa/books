"""One ten-change study from 999. Source of color is study, never the reference.
Usage: python lote_perfiles_1001.py ORIGINAL.png SELECCION_999_ESTUDIO.png OUT [--plan]
--plan writes requested change and exact envelope per ID without preparing any raster.
"""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates, gaussian_filter1d, gaussian_filter
from scipy.interpolate import PchipInterpolator
from scipy.signal import find_peaks
# Warp: fixed procedural envelope, station/edge/offset anchors, half-span in normal direction.
# Fill: explicit material mask; donor delta samples remaining study pixels.
JOBS={
 'A1':((921,307,945,338),'y',[(921,334,0),(925,330,-4),(930,328,-5),(935,322,-4),(940,319,-3),(945,315,0)],8),
 'A3':((1044,326,1077,357),'x',[(326,1054,0),(330,1055,4),(336,1058,3),(345,1060,3),(351,1061,2),(357,1060,0)],9),
 'A4':((1105,353,1128,368),'receiver',[(353,1117,0),(356,1116,2.4),(360,1115,2.0),(364,1115,1.3),(368,1114,0)],7),
 'A5':((1057,379,1075,400),'fill',[(1060,383),(1066,381),(1071,386),(1073,391),(1070,396),(1064,395),(1060,391)],(0,-7,.72)),
 'B3':((1137,312,1150,335),'y',[(1137,322,0),(1141,322,1),(1143,323,2),(1145,324,2),(1150,328,0)],7),
 'B4':((1188,342,1204,360),'y',[(1188,356,0),(1193,354,-3),(1198,353,-4),(1204,350,0)],7),
 'C3':((1225,222,1242,246),'fill',[(1234,228),(1237,227),(1239,231),(1237,235),(1234,239),(1232,243),(1229,240),(1230,235)],(-2,9,.76)),
 'C4':((1257,196,1288,221),'x',[(196,1277,0),(201,1276,-1),(204,1276,-1),(207,1276,1),(210,1275,3),(213,1272,5),(216,1269,5),(221,1269,0)],12),
 'D1':((1277,257,1303,275),'x',[(257,1284,0),(260,1284,3),(263,1286,3),(266,1288,2.5),(269,1289,2.5),(275,1291,0)],10),
 'D3':((1257,301,1284,322),'x',[(301,1275,0),(306,1274,1),(309,1273,1.6),(315,1270,1.6),(318,1268,1.3),(322,1265,0)],8),
}
HOLD={
 'A2':'unstable crossing branch',
 'B1':'keep the supported section beneath A',
 'B2':'keep the measured mid-arc; no width change',
 'C1':'keep aligned center, unstable endpoints',
 'C2':'retain sixteen sections within one pixel',
 'D2':'retain lower outer silhouette',
 'D4':'upper branch nearly aligned in two valid sections; no rim shift',
 'D5':'lower peak belongs to attached shadow, mask not established',
}
# Evaluation as signed one-edge positions; they are not physical widths.
READS={
 'A1':('y',[(925,321,334,1),(930,317,332,1),(935,314,326,1),(940,312,323,1)]),
 'A3':('x',[(330,1052,1066,-1),(336,1053,1067,-1),(345,1056,1068,-1),(351,1057,1069,-1)]),
 'A4':('x',[(356,1112,1123,1),(360,1110,1124,1),(362,1110,1123,1)]),
 'B3':('y',[(1141,319,327,1),(1143,320,329,1),(1145,321,330,1)]),
 'B4':('y',[(1193,345,358,1),(1198,343,357,1)]),
 'C4':('x',[(204,1271,1281,1),(210,1270,1283,1),(213,1267,1282,1),(216,1266,1280,1)]),
 'D1':('x',[(260,1281,1293,1),(263,1283,1294,1),(266,1285,1295,1),(269,1286,1296,1)]),
 'D3':('x',[(306,1270,1280,-1),(309,1269,1279,-1),(315,1267,1276,-1),(318,1265,1274,-1)]),
}
def overlap(a,b):
    return min(a[2],b[2])>=max(a[0],b[0]) and min(a[3],b[3])>=max(a[1],b[1])
def plan(d):
    assert len(set(JOBS))>=10 and len(set(JOBS)|set(HOLD))==18 and not set(JOBS)&set(HOLD)
    for k,(a,*_) in JOBS.items():
        assert not any(overlap(a,b) for l,(b,*_) in JOBS.items() if k!=l)
    with (d/'plan_1001.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','envelope','decision'])
        for k in sorted(JOBS.keys()|HOLD.keys()):
            v=JOBS.get(k)
            w.writerow([k,':'.join(map(str,v[0])) if v else '',v[1] if v else HOLD[k]])
def read_ref(path):
    raw=np.asarray(Image.open(path).convert('RGB'))
    y,x=np.indices((259,434),dtype=float)
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    return Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
def coords(a,xx,yy):
    return np.stack([map_coordinates(a[...,k],(yy-175,xx-876),order=1,mode='nearest') for k in range(3)],-1)
def patch(a,y,x,kind,knots,param):
    if kind=='fill':
        mask=Image.new('L',(a.shape[1],a.shape[0]));ImageDraw.Draw(mask).polygon([(u-876,v-175) for u,v in knots],fill=255)
        w=gaussian_filter(np.asarray(mask,dtype=float)/255,.95)
        dx,dy,opacity=param
        v=coords(a,x+dx,y+dy)
        # Keep each fill a material patch rather than a constant dark stroke.
        return a+(v-a)*(w*opacity)[...,None]
    horizontal=kind in ('x','receiver')
    s,n=(y,x) if horizontal else (x,y)
    ss,edge,offset=np.asarray(knots,dtype=float).T
    e=PchipInterpolator(ss,edge)(np.clip(s,ss[0],ss[-1]))
    shift=PchipInterpolator(ss,offset)(np.clip(s,ss[0],ss[-1]))
    shift=np.where((s<ss[0])|(s>ss[-1]),0.,shift)
    u=(n-e)/param
    taper=np.cos(.5*np.pi*np.clip(u,-1,1))**2
    displacement=shift*taper
    v=coords(a,x-displacement if horizontal else x,y if horizontal else y-displacement)
    if kind=='receiver':
        # Lower A4: neutralize dragged skin in the newly exposed receiver using a
        # nearby skin sample, not the narrow dark extension from the older test.
        receptor=np.clip((n-e-displacement-1.0)/2,0,1)*np.clip((5-(n-e-displacement))/2,0,1)
        w=(receptor*np.minimum(abs(displacement)/3,.65))[...,None]
        v=v*(1-w)+coords(a,x+2,y-2)*w
    return v
def lum(im):
    return np.asarray(im.convert('L'),dtype=float)
def edge(m,axis,s,l,h,sign):
    start=l-4
    if axis=='x':v=np.median(m[s-176:s-173,start-876:h+5-876],axis=0)
    else:v=np.median(m[start-175:h+5-175,s-877:s-874],axis=1)
    g=sign*np.gradient(gaussian_filter1d(v,1.15))
    pts=sorted((int(i) for i in find_peaks(g)[0] if l<=start+i<=h and g[i]>=4.25),key=lambda i:-g[i])
    if not pts or len(pts)>1 and g[pts[1]]>=.8*g[pts[0]]:return ''
    return start+pts[0]
def cropmed(m,b):
    l,t,r,bot=b;return int(np.median(m[t-175:bot-175,l-876:r-876]))
def run(ref,study,dest,dry):
    d=Path(dest);d.mkdir(exist_ok=True,parents=True);plan(d)
    if dry:return
    b=Image.open(study).convert('RGB');assert b.size==(434,259)
    o=read_ref(ref)
    a=np.asarray(b,dtype=float);out=a.copy()
    yy,xx=np.indices(a.shape[:2]);xx+=876;yy+=175
    mask_union=np.zeros(a.shape[:2],dtype=bool)
    for k,(box,kind,knots,param) in JOBS.items():
        l,t,r,bot=box
        support=(xx>=l)&(xx<=r)&(yy>=t)&(yy<=bot)
        assert not np.any(mask_union&support)
        mask_union |= support
        v=patch(a,yy,xx,kind,knots,param)
        # Softer join only at the two-pixel envelope margin, not over the true edge.
        margin=np.clip(np.minimum.reduce((xx-l,r-xx,yy-t,bot-yy))/2,0,1)[...,None]
        out[support]=(a+(v-a)*margin)[support]
    cand=np.clip(np.rint(out),0,255).astype('uint8');im=Image.fromarray(cand)
    changed=np.any(cand!=a,axis=-1);assert not np.any(changed & ~mask_union)
    im.save(d/'PERFILES_1001_ESTUDIO.png')
    base=np.array(b)
    red=base.copy();red[changed]=(0.45*red[changed]+0.55*np.array([245,22,32])).astype(np.uint8)
    red=Image.fromarray(red)
    images=[o,b,im,Image.blend(o,im,.5),red]
    names=('Original','999','1001','Original + 1001 (50%)','Red: 1001 vs 999')
    pane=Image.new('RGB',(1324,580),'#f4f0e9')
    g=ImageDraw.Draw(pane);f=ImageFont.truetype('DejaVuSans.ttf',14)
    for j,(z,name) in enumerate(zip(images,names)):
        X=8+(j%3)*438; Y=8+(j//3)*285
        pane.paste(z,(X,Y+18));g.text((X,Y),name,font=f,fill='black')
    pane.save(d/'PERFILES_1001_PIE.jpg',quality=78,optimize=True)
    loc=Image.new('RGB',(940,1084),'#f4f0e9');g=ImageDraw.Draw(loc)
    for i,(k,(box,*_)) in enumerate(JOBS.items()):
        l,t,r,u=box;w=(r-l+1)*2;h=(u-t+1)*2
        for j,(z,n) in enumerate(zip((o,b,im,red),('Original','999','1001','Diff'))):
            X=8+(i%2)*465+j*115; Y=8+(i//2)*213
            cr=z.crop((l-876,t-175,r-875,u-174)).resize((w,h),Image.Resampling.NEAREST)
            loc.paste(cr,(X,Y+20));g.text((X,Y),k+' '+n,font=f,fill='black')
    loc.crop((0,0,940,976)).save(d/'PERFILES_1001_RECORTES.jpg',quality=80,optimize=True)
    pix=[lum(x) for x in (o,b,im)]
    with (d/'cotejo_1001.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['id','changed_pixels','metric','station','original','999','1001'])
        for k,(box,*_) in JOBS.items():
            l,t,r,u=box; count=int(changed[t-175:u-174,l-876:r-875].sum());assert count>0
            if k in READS:
                axis,rs=READS[k]
                for s,l,h,sign in rs:wr.writerow([k,count,'peak',s,*(edge(m_,axis,s,l,h,sign) for m_ in pix)])
            else:
                boxes={'A5':[(1062,391,1070,395),(1062,398,1070,401)],'C3':[(1232,228,1237,234),(1242,228,1248,234)]}[k]
                for test,q in zip(('face','control'),boxes):wr.writerow([k,count,test,';'.join(map(str,q)),*(cropmed(m_,q) for m_ in pix)])
    print('one candidate',int(changed.sum()),'changed pixels')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('ref');p.add_argument('study');p.add_argument('dest');p.add_argument('--plan',action='store_true');a=p.parse_args()
    run(a.ref,a.study,a.dest,a.plan)
