"""Cuenco volcado aislado. Dibujo por código de una forma de revolución, sin imagen de entrada."""
from pathlib import Path
import math, random
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
W,H,S=1320,646,3
X0,Y0,X1,Y1=356,127,900,543
ww,hh=(X1-X0)*S,(Y1-Y0)*S
rng=np.random.default_rng(13344)
Y,X=np.ogrid[:hh,:ww]; X=X.astype('float32')/S+X0; Y=Y.astype('float32')/S+Y0
C=(639,395); scale=232.0
u=(X-C[0]+2.5*np.sin(Y*.011)+1.2*np.sin(Y*.038))/scale; v=(C[1]-Y+1.3*np.sin(X*.026)+1.2*np.sin(X*.009))/scale
e=math.radians(26)
sn,cs=math.sin(e),math.cos(e)
y0=sn*v; z0=cs*v
# La cara visible de un casco elipsoidal truncado se obtiene a partir de su volumen,
# no dibujando una mancha con la forma de una cúpula.
def wood_noise(rows,cols):
    z=rng.integers(10,247,(rows,cols),dtype=np.uint8)
    return np.asarray(Image.fromarray(z).resize((ww,hh),Image.Resampling.BICUBIC),dtype=np.float32)-127
small=wood_noise(95,105);wash=wood_noise(25,34)
grain=rng.normal(0,3.8,(hh,ww)).astype('float32')
dist=np.full((hh,ww),-np.inf,dtype=np.float32)
value=np.zeros_like(dist)
# Luminancia de grafito; luz alta derecha y transición de contacto.
L=np.array([.56,-.44,.68],dtype=np.float32);L/=np.linalg.norm(L)
def register(t,valid,nx,ny,nz,mat):
    global dist,value
    x=np.broadcast_to(u,t.shape);y=y0-cs*t;z=z0+sn*t
    lx=nx*L[0]+ny*L[1]+nz*L[2]
    lit=np.maximum(lx,0)
    theta=np.arctan2(y,x)
    if mat=='cuerpo':
        # Fibras que cruzan el casco con orientación y ritmo variables.
        m=x*.61+y*.28+z*.53+.025*np.sin(theta*2.7+z*8)+.019*np.sin(y*18+x*5+z*7)
        p=m*86+2.9*np.sin(m*14)+.73*np.sin(z*29+theta*3.2)
        w0=np.sin(p)
        fibres=3.0*w0+2.0*np.sin(p*2.75+.22*np.sin(y*98))+1.2*np.sin(p*6.7+theta*3)
        fibres+=2.6*np.sin((x*.29+y*.72+z*.2)*147+.48*np.sin(z*83))
        chips=-8*np.maximum(0,np.sin(p*1.1))*np.maximum(0,np.cos(y*91+z*67))**4
        contact=37*np.exp(-np.maximum(0,z)/.095)
        pale=149+69*lit+5*np.clip(nz,0,1)+fibres+chips-contact+small*.073+wash*.073+grain
    elif mat=='pie':
        p=theta*83+z*39+2.6*np.sin(theta*4+z*8)
        fn=4.8*np.sin(p)+3.6*np.sin(p*2.7)+2.9*np.cos(theta*127+z*66)
        pale=151+74*lit+fn+small*.079+grain-29*np.exp(-np.maximum(0,z-.69)/.039)
    else:
        R=np.hypot((x+.10)*1.13,y-.045)
        phase=R*156+4.4*np.sin(R*16)+1.2*np.sin(theta*3)+.45*np.sin(y*48)
        ring=3.6*np.cos(phase)+1.6*np.cos(phase*2.14)+1.4*np.sin(x*196+y*13)
        fleck=-10*np.maximum(0,np.sin(theta*69+R*45))**5*np.exp(-R*1.7)
        pale=166+53*lit+ring+fleck+small*.086+wash*.082+grain
    replace=valid&(t>dist)
    dist=np.where(replace,t,dist)
    value=np.where(replace,pale,value)
Hc=.825
A=cs**2+sn**2/Hc**2
B=-2*cs*y0+2*sn*z0/Hc**2
D=B**2-4*A*(u*u+y0*y0+(z0/Hc)**2-1)
t=(-B+np.sqrt(np.maximum(0,D)))/(2*A)
Z=z0+sn*t; Q=y0-cs*t
nx=np.broadcast_to(u,t.shape);ny=Q;nz=Z/(Hc*Hc)
m=np.maximum(.00001,np.sqrt(nx*nx+ny*ny+nz*nz))
register(t,(D>=0)&(Z>=.017)&(Z<=.775),nx/m,ny/m,nz/m,'cuerpo')
def cyl(radius,lo,hi,mat,bevel=0):
    # Analytic front intersection, with the upper plane registered separately.
    q=np.sqrt(np.maximum(0,radius**2-u*u))
    t=(y0+q)/cs+np.zeros_like(u)
    z=z0+sn*t
    nx=np.broadcast_to(u/radius,t.shape); ny=np.broadcast_to(-q/radius,t.shape);nz=np.zeros_like(t)
    if bevel:
        w=np.clip((z-hi+bevel)/bevel,0,1); nz=.66*w; ny=ny*np.sqrt(1-nz*nz);nx=nx*np.sqrt(1-nz*nz)
    register(t,(np.abs(u)<=radius)&(z>=lo)&(z<=hi),nx,ny,nz,mat)
    top=(hi-z0)/sn+np.zeros_like(u)
    Q=y0-cs*top; inside=(u*u+Q*Q<=radius**2)
    register(top,inside,np.zeros_like(top),np.zeros_like(top),np.ones_like(top),'tapa' if mat=='pie' else mat)
# Aro inferior: discreto. Cuello del pie separado para que el cordel pueda rodearlo.
cyl(1.0,0,.022,'cuerpo',.009)
cyl(.357,.754,.859,'pie',.022)
visible=np.isfinite(dist)
def rgba(v,a):
    return Image.fromarray(np.uint8(np.clip(np.stack([v+3.1,v+.5,v-2.8,a],axis=-1),0,255)),'RGBA')
body=rgba(value,np.where(visible,255,0))
# Trazos abiertos: cruzan la forma, pero cambian de dirección y densidad al tocar luz o borde.
pen=Image.new('RGBA',(ww,hh)); d=ImageDraw.Draw(pen)
r=random.Random(955)
for j in range(12000):
    x=r.uniform(17,ww-17);y=r.uniform(14,hh-14)
    if not visible[int(y),int(x)]:continue
    pale=float(value[int(y),int(x)])
    wx=x/S+X0;wy=y/S+Y0
    distx=(wx-630)/233
    if wy<205:
        theta=math.atan2((wy-182)*1.8,(wx-645))
        dx=-math.sin(theta);dy=math.cos(theta)*.46
    else:
        dx=.52+distx*.25;dy=-.59+distx*.21
        if j%7==0:dx,dy=dy*.7,-dx*.8
    L=r.uniform(2.4,16.9)*S; a=r.uniform(.21,1)
    if j%13==0: L*=2.0
    q=[]
    for k in range(9):
        t=k/8;q.append((x+L*dx*t+r.gauss(0,.35),y+L*dy*t+math.sin(t*math.pi)*r.gauss(0,.62)))
    col=r.choice([60,81,104,121,154,215,232])
    for k in range(8):
        u=(k+.5)/8
        m=.32+.68*math.sin(math.pi*u)
        alpha=max(0,round(r.uniform(21,102)*a*m*(1.12-.31*pale/255)))
        d.line(q[k:k+2],(col+2,col,col-2,alpha),max(1,round(r.uniform(1.0,2.4)*m)))
# Unas pocas vetas largas y rotas son más legibles que repetir el mismo grano por toda la cúpula.
def veta(a,b,amp,tono):
    ax,ay=a; bx,by=b
    pts=[]
    for i in range(71):
        t=i/70
        pts.append(((ax+(bx-ax)*t-X0+amp*math.sin(math.pi*t))*S,
                    (ay+(by-ay)*t-Y0+.34*amp*math.sin(math.pi*t)+.36*math.sin(t*56))*S))
    for j in range(len(pts)-1):
        if r.random()<.25 or j%29 in (10,11,12):continue
        opacity=int(r.uniform(21,83)*(.52+.48*math.sin(math.pi*j/70)))
        d.line(pts[j:j+2],(tono+3,tono,tono-3,opacity),r.choice((1,2,2,3)))
for j in range(54):
    a=(r.uniform(429,735),r.uniform(287,486))
    b=(a[0]+r.uniform(14,79),a[1]-r.uniform(17,84))
    veta(a,b,r.uniform(-11,-1),r.choice((80,108,140,188,216,231)))
for j in range(22):
    a=(r.uniform(591,704),r.uniform(181,222))
    b=(a[0]+r.uniform(1,13),a[1]-r.uniform(4,17))
    veta(a,b,r.uniform(-2,1.3),r.choice((95,117,185,223)))
from PIL import ImageChops
pen.putalpha(ImageChops.multiply(pen.getchannel('A'),body.getchannel('A')))
body=Image.alpha_composite(body,pen)
# Sombra de contacto guardada separadamente; no enmascara un borde flotante.
dx=(X-641)/229;dy=(Y-445)/51
ground=75*np.exp(-(dx**2+dy**2))
arc=395+sn*232*np.sqrt(np.maximum(0,1-((X-639)/232)**2))+2.0
band=np.exp(-((Y-arc)/8)**2)*np.clip(1-((X-639)/242)**4,0,1)
ground=ground+127*band
shadow=rgba(np.full((hh,ww),54,dtype='float32'),ground).filter(ImageFilter.GaussianBlur(2.15*S))
def save_layer(im,p):
    f=Image.new('RGBA',(W,H));f.alpha_composite(im.resize((X1-X0,Y1-Y0),Image.Resampling.LANCZOS),(X0,Y0));f.save(p,optimize=True)
save_layer(body,'CUENCO_VOLCADO_CAPA_1320x646.png')
save_layer(shadow,'CUENCO_VOLCADO_SOMBRA_1320x646.png')
def paper(w,h):
    n0=rng.integers(30,228,(17,25),dtype=np.uint8)
    m=np.asarray(Image.fromarray(n0).resize((w,h),Image.Resampling.BICUBIC),float)
    v=242+(m-127)*.072+rng.normal(0,1.8,(h,w))
    return rgba(v,np.full(v.shape,255))
flat=Image.alpha_composite(Image.alpha_composite(paper(ww,hh),shadow),body)
p=paper(970,740)
p.alpha_composite(flat.resize((790,604),Image.Resampling.LANCZOS),(90,50))
d=ImageDraw.Draw(p)
try:f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
except OSError:f=ImageFont.load_default()
d.text((90,38),'ESTUDIO AISLADO · CUENCO VOLCADO',font=f,fill=(61,57,51,255))
p.convert('RGB').save('CUENCO_VOLCADO_ESTUDIO.jpg',quality=93,optimize=True)
