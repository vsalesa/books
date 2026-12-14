"""Replace a heel band from locally observed study values; preserve all contours."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates,gaussian_filter
argv=sys.argv
p=Path(argv[1]); src=p.read_text(); h={}
try:
    sys.argv=list(argv[1:12])
    exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),h)
finally:
    sys.argv=argv
g=h['g']; raw=h['raw']; A,B,C,D=[h[x] for x in ('A','B','C','D')]
ref=h['ref']; base=h['base']; pre=h['V'][761]
rgb=np.asarray(pre,dtype=float); X,Y,wall,shelf,top,v=[g[k] for k in ('X','Y','wall','shelf','top','v')]
smooth=raw['smooth']
def ramp(z):return smooth(np.clip(z,0,1))
def win(x,a,b,s):return ramp((x-a)/s)*ramp((b-x)/s)
def pulse(r,s):return np.exp(-.5*(r/s)**2)
def crop(i,b):return i.crop((b[0]-876,b[1]-175,b[2]-876,b[3]-175))
# The reference's bright edge breaks into small raised joins; the smooth
# band in 761 meets a dark continuous cut. First lift existing adjacent
# material (never pixels from the reference) into the artificial band.
# Sample along the sidewall in normalised coordinates; no wall/skin mix.
fat=np.maximum(3,raw['fat'])
idx=X-876
def strip_sample(t,d=0):
    row=top+fat*t-175
    return np.stack([map_coordinates(rgb[...,c],[row,idx+d],order=1,mode='nearest') for c in range(3)],axis=-1)
left=strip_sample(.51); right=strip_sample(.66)
target=.69*left+.31*right
band=wall*win(X,1186,1287,13)*pulse(v-(.31+.048*np.sin((X-1216)*.051)),.135)
# Preserve fine relief while removing the low-frequency brightness ridge.
blur=gaussian_filter(rgb,sigma=(1.03,1.08,0))
valfield=(target-blur)*band[...,None]
# Bridge the new material from the upper join into the sidewall at
# separate, hand-placed locations. No repeated highlights along the rim.
parts=[(1192,1209,.26,.56,22),(1211,1233,.17,.51,27),(1239,1257,.29,.61,20),(1258,1279,.23,.49,26)]
ties=np.zeros_like(Y)
for j,(lo,hi,a,b,m) in enumerate(parts):
    t=np.clip((X-lo)/(hi-lo),0,1)
    curve=a+(b-a)*t+.086*np.sin(np.pi*t)
    bulge=.102+.025*np.sin(np.pi*t)
    cut=win(X,lo,hi,4.7)
    ties+=wall*cut*m*(pulse(v-curve,bulge)-.64*pulse(v-curve-.18,.084))
    ties+=shelf*pulse(X-lo-4,2.4)*pulse(top-Y-1.6,1.2)*(12+2*j)
# The rear platform is wide and flat. Paint a wedge directed under the
# foot on the platform only, with one lost edge and one lower plane.
along=win(X,1169,1249,13)
depth=top-Y
width=6.9+4.8*pulse(X-1215,16)
broad=shelf*along*(-20*pulse(depth-width,4.2)+11*pulse(depth-2.7,2.0))
# Keep the already lighter hierarchy. Cap only the offset, not the pixels.
tint=np.array([1.028,1,.947])
V={}
for n,(a,b,c) in {769:(.98,0,0),770:(1.39,0,0),771:(1.16,.9,0),772:(0,0,1.2),773:(1.23,1.10,1.11),774:(1.55,1.23,1.35)}.items():
    field=a*np.clip(valfield,-46,40)+(b*ties+c*broad)[...,None]*tint
    out=np.uint8(np.clip(np.rint(rgb+field),0,255)); ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~((wall>0)|(shelf>0)))
    assert not np.any(ch&((A>0)|(B>0)|(C>0)|(D>0)))
    V[n]=Image.fromarray(out)
    print(n,int(ch.sum()),[int((ch&(q>0)).sum()) for q in (shelf,wall)],
     [round(float(np.median(out[q>.7]@np.array([.213,.715,.072]))),1) for q in (shelf,wall,raw['A'],raw['B'],D)])
best=int(sys.argv[12]) if len(sys.argv)>12 else 773
im=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),pre,Image.fromarray(np.uint8(np.any(np.asarray(im)!=rgb,axis=-1))*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_RECONSTRUIR_CANTO_'
tiles=[('Original',ref),('690',base),('761',pre)]+[(str(k),v) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]
z=Image.new('RGB',(1260,((len(tiles)+2)//3)*270),bg)
for k,(tag,i) in enumerate(tiles):add(z,i,tag,(k%3)*420,(k//3)*270+30,420,236)
z.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,390),bg)
for row,(name,box) in enumerate([('Canto del talón / Heel sidewall',(1187,310,1299,363)),('Plataforma / Platform',(1167,313,1254,365))]):
    ImageDraw.Draw(m).text((12,row*195+4),name,font=font(16),fill='#38291f')
    for k,(tag,i) in enumerate([('Original',ref),('761',pre),(str(best),im),('Rojo / Changes',red)]):
        add(m,crop(i,box),tag,k*220,row*195+51,220,133,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
