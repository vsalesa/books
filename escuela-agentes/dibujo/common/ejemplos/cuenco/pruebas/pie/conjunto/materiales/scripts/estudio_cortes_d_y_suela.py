"""Measure D and the heel ridge, then replace only measured false highlights."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates,gaussian_filter
argv=sys.argv
p=Path(argv[1]); src=p.read_text(); h={}
try:
    sys.argv=list(argv[1:14])
    exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),h)
finally:
    sys.argv=argv
g,raw=h['g'],h['raw'];ref=h['ref'];pre=h['V'][779];base=h['pre']
D=h['D']; X,Y,wall,top,v=[g[k] for k in ('X','Y','wall','top','v')]
A,B,C=[h[k] for k in ('A','B','C')]
rgb=np.asarray(pre,dtype=float); lum=np.array([.213,.715,.072])
LR=np.asarray(ref,dtype=float)@lum
def read(z,x,y): return map_coordinates(z,[y-175,x-876],order=1,mode='nearest')
def ribbon(y,x,s):return np.exp(-.5*((y-x)/s)**2)
def ramp(t):
    t=np.clip(t,0,1);return t*t*(3-2*t)
rgbY=rgb@lum
records=[]
for x in [1198,1213,1228,1243,1258,1273]:
    topx=float(top[0,x-876])
    yy=topx+np.arange(-5.,7.1,1.)
    a=read(rgbY,np.ones_like(yy)*x,yy)
    b=read(LR,np.ones_like(yy)*x,yy)
    # First ridge around the seam, not skin/platform far above or wall low down.
    sel=(yy>=topx-3.1)&(yy<=topx+4.1)
    iy=int(np.argmax(np.where(sel,a,-1e9)))
    records.append((x,yy[iy],int(round(a[iy])),round(topx,2)))
    print('ridge',x,round(yy[iy],2),round(a[iy],1),round(topx,2),np.rint(a).astype(int).tolist(),np.rint(b).astype(int).tolist())
# Three separate visible-level cuts, with short diagonal normals at the turn.
# Rough boundaries are recorded for observation, not used to warp the study.
dcuts=[((1273,273),(1290,271)),((1268,297),(1292,292)),((1253,314),(1281,322))]
for (lx,ly),(rx,ry) in dcuts:
    t=np.linspace(0,1,13);xx=lx+(rx-lx)*t;yy=ly+(ry-ly)*t
    print('D',lx,ly,rx,ry,'original',np.rint(read(LR,xx,yy)).astype(int).tolist(),
          '761',np.rint(read(np.asarray(base)@lum,xx,yy)).astype(int).tolist(),
          '779',np.rint(read(rgbY,xx,yy)).astype(int).tolist())
xr,yr,_,_=np.asarray(records).T
center=np.interp(X,xr,yr)
# A narrow support at the observed join, and no contact with the skin/straps.
# The historical platform and wall masks leave a protected transition gap;
# bridge it ONLY on the sidewall side of the measured material edge.
old_shelf=h['shelf']
lack=(np.maximum.reduce((A,B,C,D))==0)
edge_zone=lack*ramp((X-1193)/6)*ramp((1280-X)/7)
edge_zone*=np.where(Y>=top-2.2,1,old_shelf)
edge_zone*=np.where(Y<=top+6.6,1,0)
texture=(rgb-gaussian_filter(rgb,sigma=(1.03,1.1,0)))
local=np.stack([read(rgb[...,k],X,top+5.0) for k in range(3)],axis=-1)
shift=np.clip(local-(rgb-texture),-41,25)
# Cut the ridge only where short light units do not resume.
cuts=np.zeros_like(Y); relight=np.zeros_like(Y)
for cx,w,off in [(1202,4.2,-.4),(1218,5.3,.7),(1237,3.8,-.4),(1254,5.0,.4),(1272,3.1,-.2)]:
    cuts+=ribbon(X,cx,w)*ribbon(Y,center+off,1.6)
for cx,w,oy,t in [(1211,2.4,.2,10),(1228,3.5,1.1,12),(1244,1.9,.2,8),(1265,3.1,1.,11)]:
    relight+=ribbon(X,cx,w)*ribbon(Y,center+oy+.12*(X-cx),.83)*t
tone=edge_zone*np.clip(cuts,0,1)
# D: use the darker short near-skin cut only within the observed short bend.
axis=np.interp(Y,[271,293,319],[1275.3,1270.7,1258.9])
dshade=D*ramp((Y-271)/7)*ramp((321-Y)/8)*ribbon(X,axis,1.55)
tint=np.array([1.028,1,.947])
V={}
for n,(aa,bb,cc) in {781:(.85,0,0),782:(1.25,0,0),783:(1.25,.95,0),784:(0,0,1),785:(1.25,.95,.9),786:(1.56,1.24,1.05)}.items():
    field=aa*shift*tone[...,None]+(bb*edge_zone*relight-cc*19*dshade)[...,None]*tint
    out=np.uint8(np.clip(np.rint(rgb+field),0,255)); ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~((edge_zone>0)|(D>0)))
    assert not np.any(ch&((A>0)|(B>0)|(C>0)))
    V[n]=Image.fromarray(out)
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (D,edge_zone)],
      [round(float(np.median(out[q>.7]@lum)),1) for q in (old_shelf,wall,raw['A'],raw['B'],D)])
best=int(sys.argv[13]) if len(sys.argv)>13 else 785
im=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),pre,Image.fromarray(np.uint8(np.any(np.asarray(im)!=rgb,axis=-1))*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
def crop(img,b):return img.crop((b[0]-876,b[1]-175,b[2]-876,b[3]-175))
P='PIE_SANDALIA_CORTES_D_SUELA_'
tiles=[('Original',ref),('761',base),('779',pre)]+[(str(k),v) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]
z=Image.new('RGB',(1260,((len(tiles)+2)//3)*270),bg)
for k,(tag,i) in enumerate(tiles):add(z,i,tag,(k%3)*420,(k//3)*270+30,420,236)
z.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,390),bg)
for row,(name,box) in enumerate([('D · Giro / Turn',(1243,258,1301,329)),('Cresta de luz / Light ridge',(1187,310,1299,363))]):
    ImageDraw.Draw(m).text((12,row*195+4),name,font=font(16),fill='#38291f')
    for k,(tag,i) in enumerate([('Original',ref),('779',pre),(str(best),im),('Rojo / Changes',red)]):
        add(m,crop(i,box),tag,k*220,row*195+51,220,133,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True); red.save(P+'CAMBIOS.png',optimize=True)
box=(1189,259,1299,359)
z=Image.new('RGB',(880,445),bg)
for j,(name,img) in enumerate([('Original',ref),('779',pre)]):
    c=crop(img,box).resize((440,400))
    def xy(x,y):return((x-box[0])*4,(y-box[1])*4)
    d=ImageDraw.Draw(c)
    for k,((x,y),(xx,yy)) in enumerate(dcuts,1):
        a,b=xy(x,y),xy(xx,yy);d.line((a,b),fill='#4de0cf',width=2);d.text((a[0]-13,a[1]-9),str(k),fill='#1d473c',font=font(14))
    for x,y,l,tx in records:
        x1,y1=xy(x,y);d.line((xy(x,tx-4),xy(x,tx+6)),fill='#f5cb50',width=2)
        if j: d.ellipse((x1-4,y1-4,x1+4,y1+4),fill='#b13142')
    z.paste(c,(440*j,29));ImageDraw.Draw(z).text((440*j+8,4),name,fill='#38291f',font=font(18))
z.save(P+'MAPA.png',optimize=True)
