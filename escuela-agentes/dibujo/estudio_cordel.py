"""Cordel aislado de tres cabos. Dibujo original por código; no usa ninguna imagen de entrada."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import distance_transform_edt, gaussian_filter
W,H,S=1320,646,3
X0,Y0,X1,Y1=90,140,756,529
ww,hh=(X1-X0)*S,(Y1-Y0)*S
rng=np.random.default_rng(1391)
r=random.Random(631)
points=[(469,506),(430,488),(392,460),(353,432),(306,410),(270,412),(224,434),(185,433),(149,408),(123,387),(141,363),(180,355),(220,359),(263,367),(300,371),(334,360),(369,341),(406,311),(452,283),(486,251),(513,220),(543,194),(575,199),(606,214),(643,221),(680,217),(709,201),(721,185)]
def spline(q):
    p=[q[0],*q,q[-1]]
    out=[]
    for i in range(len(p)-3):
        a,b,c,d=np.array(p[i:i+4],float)
        for t in np.linspace(0,1,71,endpoint=False):
            out.append(.5*(2*b+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
    return np.asarray([*out,p[-1]],dtype=np.float32)
curve=spline(points)
length=np.r_[0,np.cumsum(np.linalg.norm(np.diff(curve,axis=0),axis=-1))]
ss=np.linspace(0,length[-1],round(length[-1]*8)+1).astype(np.float32)
cx=np.interp(ss,length,curve[:,0]).astype(np.float32)
cy=np.interp(ss,length,curve[:,1]).astype(np.float32)
tx=np.gradient(cx); ty=np.gradient(cy);mag=np.maximum(1e-5,np.sqrt(tx**2+ty**2));tx/=mag;ty/=mag
ix=np.rint((cx-X0)*S).astype('int32'); iy=np.rint((cy-Y0)*S).astype('int32')
labels=np.full((hh,ww),-1,dtype=np.int32); labels[iy,ix]=np.arange(len(ss),dtype=np.int32)
nearest=distance_transform_edt(labels<0,return_distances=False,return_indices=True)
idx=labels[tuple(nearest)]; del nearest,labels
Y,X=np.ogrid[:hh,:ww]; X=X.astype('float32')/S+X0; Y=Y.astype('float32')/S+Y0
l=ss[idx]; nx=-ty[idx]; ny=tx[idx]
x=X-cx[idx];y=Y-cy[idx];dist=np.hypot(x,y)
trans=x*nx+y*ny
frontshade=np.exp(-((trans-2.0)/5.7)**2)*.21
direction=.18*nx-.3*ny
# Giro no perfectamente periódico. Cuando una hebra retrocede, la otra la tapa.
helical_phase=math.tau*(l/21.2+.22*np.sin(l/41.)+.083*np.sin(l/11.2))
envelope=(.88+.12*np.sin(l*.023+.8)+.055*np.sin(l*.084))
cyl_rad=3.82*envelope
axis_rad=2.69*envelope
max_z=np.full((hh,ww),-100.,dtype='float32')
shade=np.zeros_like(max_z); opa=np.zeros_like(max_z)
darkest=np.zeros_like(max_z); pennoise=rng.normal(0,4.7,(hh,ww)).astype('float32')
for i,col in enumerate((158,150,155)):
    phase=helical_phase+(i*math.tau/3)
    r0=cyl_rad*(1+.07*np.sin(l*.065+i))
    ds=trans-axis_rad*np.sin(phase)
    h2=r0*r0-ds*ds
    z=axis_rad*np.cos(phase)+np.sqrt(np.maximum(0,h2))
    is_top=(h2>0)&(z>max_z)
    j=ds/np.maximum(r0,.1)
    ns=ds/r0
    nz=np.sqrt(np.clip(1-ns*ns,0,1))
    # Surcos finos orbitando en una hebra, no rayas rectas encima de todo.
    flow=ds*4.23+l*.51+i*.7+.37*np.sin(l*.4)+.48*np.sin(l*.16+ds*.57)
    fibre=7*np.sin(flow)+4.2*np.sin(flow*2.1-.2)+5.0*np.sin(flow*3.57+np.sin(l*.12))
    fibre+=5.2*np.sin(l*.72+ds*.39)+4.5*np.sin(l*.17+phase*2)
    occl=10*np.exp(-((np.cos(phase)+.44)/.28)**2)
    val=col+51*nz+47*direction*ns+13*np.cos(phase)-41*frontshade-occl+fibre+pennoise
    max_z=np.where(is_top,z,max_z)
    shade=np.where(is_top,val,shade)
    opa=np.where(is_top,np.clip((r0-np.abs(ds))*S*1.6,0,1),opa)
mask=np.clip((8.25-dist)*S,0,1)
fade=np.clip(l/3.3,0,1)*np.clip((ss[-1]-l)/2.6,0,1)
alpha=opa*mask*fade
# Capas de color neutro sobre papel. Límites y fibras terminales irregulares.
def rgba(values,opacity):
    return Image.fromarray(np.uint8(np.clip(np.stack([values+4.4,values+1.,values-3.1,opacity*255],axis=-1),0,255)),'RGBA')
rope=rgba(shade,alpha)
fib=Image.new('RGBA',(ww,hh)); d=ImageDraw.Draw(fib)
for n in range(240):
    k=r.randrange(40,len(ss)-40); N=(-ty[k],tx[k]); T=(tx[k],ty[k]); offset=r.choice((-1,1))*r.uniform(4.3,6.1)
    a=np.array([cx[k]-X0+offset*N[0],cy[k]-Y0+offset*N[1]])
    ln=r.uniform(2.2,6.8); strk=r.uniform(-.75,.75)
    q=[tuple(((a+(np.array(T)*j*.76+np.array(N)*((j/ln)**1.55)*(1.8*strk))*ln)*S)) for j in np.linspace(0,1,6)]
    tone=r.randint(99,160); d.line(q,(tone+3,tone,tone-4,r.randint(36,111)),width=r.choice([1,1,2]))
for n in range(82):
    k=r.randrange(0,46) if n<53 else r.randrange(len(ss)-22,len(ss))
    end=ss[k]<6; t=-1 if end else 1
    N=np.array([-ty[k],tx[k]]); T=np.array([tx[k],ty[k]])*t
    a=np.array([cx[k]-X0,cy[k]-Y0])+N*r.uniform(-3.7,3.8)
    ln=r.uniform(3.2,20.0 if end else 6.9); s=r.uniform(-.68,.74); curl=r.uniform(-.26,.32)
    q=[tuple(((a+(T*j+N*(s*j+curl*math.sin(math.pi*j)))*ln)*S)) for j in np.linspace(0,1,13)]
    tone=r.randint(86,210);d.line(q,(tone+4,tone+1,tone-4,r.randint(77,169)),width=r.choice([1,1,2,2,3]))
rope=Image.alpha_composite(rope,fib)
# Sombra estrecha conforme al peso y al piso; se guarda aparte para montaje futuro.
drop=np.exp(-((dist-1.6)/4.3)**2)*.32
drop+=.37*np.exp(-((trans-2.5)/4.5)**2)*np.clip((7.7-dist)/4.3,0,1)
drop*=np.clip((l+.1)/9,0,1)*np.clip((ss[-1]-l+.1)/10,0,1)
sh=rgba(np.full((hh,ww),68.,dtype='float32'),drop).filter(ImageFilter.GaussianBlur(2.0*S))
shift=Image.new('RGBA',(ww,hh));shift.alpha_composite(sh,(2*S,3*S))
def positioned(im,path):
    f=Image.new('RGBA',(W,H));f.alpha_composite(im.resize((X1-X0,Y1-Y0),Image.Resampling.LANCZOS),(X0,Y0));f.save(path,optimize=True)
positioned(rope,'CORDEL_CAPA_1320x646.png')
positioned(shift,'CORDEL_SOMBRA_1320x646.png')
def paper(w,h):
    n0=rng.integers(30,228,(15,24),dtype=np.uint8)
    soft=np.asarray(Image.fromarray(n0).resize((w,h),Image.Resampling.BICUBIC),float)
    v=243+(soft-125)*.061+rng.normal(0,1.8,(h,w))
    return rgba(v,np.ones_like(v))
full=paper(ww,hh)
full=Image.alpha_composite(Image.alpha_composite(full,shift),rope)
preview=Image.new('RGB',(1010,690),(245,242,235))
canvas=paper(1010,690);preview.paste(canvas.convert('RGB'))
full_small=full.resize((843,493),Image.Resampling.LANCZOS)
preview.paste(full_small.convert('RGB'),(83,43))
# Un detalle de la curva inferior; se toma a resolución de dibujo, no upscale.
cut=full.crop(((171-X0)*S,(411-Y0)*S,(297-X0)*S,(451-Y0)*S))
# recorte largo con giro trenzado y fondo de papel
preview.paste(cut.convert('RGB'),(318,552))
draw=ImageDraw.Draw(preview)
try:
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
except OSError:
    f=ImageFont.load_default()
draw.text((83,24),'ESTUDIO AISLADO · CORDEL DE TRES CABOS',font=f,fill=(73,68,61))
draw.text((83,557),'DETALLE DEL GIRO',font=f,fill=(73,68,61))
preview.save('CORDEL_ESTUDIO.jpg',quality=93,optimize=True)
