"""Cross-seam study at two heel segments, plus an independent leather seat pass."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy.ndimage import map_coordinates, gaussian_filter
d=Path(__file__).parent
p=Path(sys.argv[1])
argv=sys.argv
try:
    sys.argv=[str(p),str(d),argv[2]]
    n={}; src=p.read_text();exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),n)
finally:
    sys.argv=argv
g=n['g'];base,ref=n['base'],n['ref'];rgb=np.asarray(base,dtype=float);lm=np.array([.213,.715,.072])
L=rgb@lm
A,B,C,D=[g[k] for k in ('A','B','C','D')]
X,Y=g['X'],g['Y']; top=g['top']; OX,OY=876,175
# Centre is placed on the continuous edge of the study, not copied from the original.
# Compare the two separate neighbourhoods around x1209 and x1258 on the same registered overlay.
cx=X[0]
center=np.interp(cx,[1178,1190,1200,1210,1220,1230,1240,1250,1260,1270,1280,1288],
                     [355,352,349,346,343,340,336,332,328,324,319,314])
def sample(im,yy):
    return np.vstack([map_coordinates(im[...,k],[yy-OY,cx-OX],order=1,mode='nearest') for k in range(3)]).T
blur=gaussian_filter(L,.66)
offsets=np.arange(-4,8)
track=np.take_along_axis(blur,np.clip(np.rint(center-OY+offsets[:,None]).astype(int),0,258),axis=0)
low=gaussian_filter(center+offsets[track.argmin(axis=0)],2.3)
Z=Y-low[None,:]
def segment(a,b):
    v=np.clip((X-a)/4,0,1)*np.clip((b-X)/5,0,1)
    return v*v*(3-2*v)
def region(a,b,w):
    return segment(a,b)*np.clip(1-abs(Z)/w,0,1)**.8*(np.maximum.reduce((A,B,C,D))==0)
m1=region(1198,1222,4.7); m2=region(1249,1271,4.3)
# Fill the seam toward values already present in neighbouring planes rather than
# painting in a stripe. The bottom and top remain separately anchored.
lo=sample(rgb,low-4.8);hi=sample(rgb,low+4.8)
tt=np.clip((Z+4.8)/9.6,0,1)
cross=(lo[None,:,:]*(1-tt[...,None])+hi[None,:,:]*tt[...,None])
field=cross-rgb
def poly(p,s):
    m=Image.new('L',base.size);ImageDraw.Draw(m).polygon([(x-OX,y-OY) for x,y in p],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(s)),float)/255
W=D*(np.maximum.reduce((A,B,C))==0)
# Adjust the short lower turn only. Preserve the existing upper leather finish.
contact=W*poly([(1237,322),(1247,317),(1256,311),(1269,304),(1266,313),(1254,322),(1247,326)],1.9)
roll=W*poly([(1255,316),(1267,309),(1274,301),(1275,306),(1268,315),(1256,320)],2.3)
turn=(-18*contact+9*roll)[...,None]*np.array([1.019,1.,.959])
V={}
for number,(a,b,c) in {820:(1,0,0),821:(0,1,0),822:(0,0,1),823:(.94,.97,.85),824:(.70,1.05,1.16)}.items():
    f=field*(a*m1+b*m2)[...,None]+c*turn
    out=np.uint8(np.clip(np.rint(rgb+f),0,255));mask=np.any(out!=rgb,axis=-1)
    assert not np.any(mask&~((m1>0)|(m2>0)|(contact>0)|(roll>0)))
    V[number]=(Image.fromarray(out),mask)
    print(number,int(mask.sum()),[int((mask&(q>0)).sum()) for q in (m1,m2,W)])
for j in (1205,1215,1255,1265):print('track',j,round(float(low[j-OX]),2))
best=int(argv[3]) if len(argv)>3 else 823
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
def crop(i,b):return i.crop((b[0]-OX,b[1]-OY,b[2]-OX,b[3]-OY))
def put(m,i,t,x,y,w,h):
    r=min(w/i.width,h/i.height)
    m.paste(i.resize((round(i.width*r),round(i.height*r)),Image.Resampling.BICUBIC),(x,y))
    ImageDraw.Draw(m).text((x+3,y-17),t,fill='#38291f',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14))
pre='PIE_TALON_PASOS_DE_JUNTA_'
z=Image.new('RGB',(1260,1008),'#f4ede3')
for i,(t,k) in enumerate([('Original',ref),('690',base)]+[(str(j),x[0]) for j,x in V.items()]+[('50 %',Image.blend(ref,im,.5))]):
    x,y=i%3*420,i//3*336;put(z,k,t,x,y+22,416,179);put(z,crop(k,(1186,296,1285,360)),t,x,y+227,415,105)
z.save(pre+'COTEJO.jpg',quality=90,optimize=True)
z=Image.new('RGB',(896,360),'#f4ede3')
for row,b in enumerate([(1193,311,1278,355),(1230,294,1280,333)]):
    for col,(t,k) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        put(z,crop(k,b),t,col*224,row*180+24,218,146)
z.save(pre+'MICRORRECORTES.png',optimize=True)
