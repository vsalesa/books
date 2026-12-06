"""Estudio original de lápiz digital: el volumen se construye con veladuras y trazos por dirección."""
from io import BytesIO
from pathlib import Path
import math, random, zipfile, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageChops
W,H=900,840
r=random.Random(243719)
n=np.random.default_rng(42)
xx,yy=np.meshgrid(np.arange(W),np.arange(H))
def noise(k):
    return np.asarray(Image.fromarray(n.integers(10,246,(k,k),dtype=np.uint8)).resize((W,H),Image.Resampling.BICUBIC),float)-128
low,mid,fib=noise(11),noise(92),n.normal(0,1.8,(H,W))
base=245+low*.044+mid*.021+fib
def tinted(v,alpha=None):
    a=np.stack([v+2.4,v+.6,v-3.1,np.full(v.shape,255) if alpha is None else alpha],axis=2)
    return Image.fromarray(np.uint8(np.clip(a,0,255)),'RGBA')
paper=tinted(base)
def mask(poly,blur=.25):
    a=Image.new('L',(W,H))
    ImageDraw.Draw(a).polygon(poly,fill=255)
    return a.filter(ImageFilter.GaussianBlur(blur))
def sample(fn,a,b,n=170):
    return [fn(a+(b-a)*t/n) for t in range(n+1)]
S=2
def stroke_field(seed):
    img=Image.new('RGBA',(W*S,H*S))
    return img,ImageDraw.Draw(img),random.Random(seed)
def pencil(draw,rng,fn,width,gray,opacity):
    steps=rng.randrange(9,18)
    center=[]
    for i in range(steps+1):
        t=i/steps
        x,y=fn(t)
        x+=rng.gauss(0,.27)
        y+=rng.gauss(0,.33)
        center.append((x*S,y*S))
    for i in range(steps):
        t=(i+.5)/steps
        p=(math.sin(t*math.pi)**.64)*.72+.28
        a=int(opacity*p*rng.uniform(.65,1.17))
        draw.line(center[i:i+2],fill=(gray+3,gray+1,gray-2,max(0,a)),width=max(1,round(width*S*p)))
def apply_marks(img, marks, mask_=None):
    q=marks.resize((W,H),Image.Resampling.LANCZOS)
    if mask_ is not None:
        q.putalpha(ImageChops.multiply(q.getchannel('A'),mask_))
    return Image.alpha_composite(img,q)
# Luz desde arriba a la izquierda; el pie toca la superficie en un único punto visual.
ground_alpha=44*np.exp(-(((xx-515)/226)**2+((yy-642)/61)**2))
ground_alpha+=128*np.exp(-(((xx-436)/94)**2+((yy-669)/9)**2))
ground_alpha+=78*np.exp(-(((xx-485)/118)**2+((yy-675)/17)**2))
ground=tinted(np.full((H,W),67.),ground_alpha)
m,d,p=stroke_field(993)
for j in range(1900):
    x=p.gauss(495,155); y=p.gauss(649,49)
    if not (45 < x < 860 and 534 < y < 774): continue
    l=p.uniform(3,27); dy=p.gauss(0,2.1)
    a=p.uniform(9,48)*(.2+.8*math.exp(-((y-643)/50)**2))
    pencil(d,p,lambda t:(x+t*l,y+t*dy),p.uniform(.62,1.45),100,int(a))
ground=apply_marks(ground,m)
# Curvas elegidas: el borde no es rueda perfecta; el casco converge hacia un pie bajo.
cx,cy=418,371
def E(theta,scale=1):
    u=237*math.cos(theta)*scale
    v=87*math.sin(theta)*scale
    return (cx+u-.31*v,cy+.126*u+v)
def B(c,t):
    t=max(0.,min(1.,t))
    # Punto sobre el casco para una curva de veta entre la boca y el pie.
    px,py=E(c)
    bx=422+82*math.cos(c)+7*math.sin(c)
    by=623+16*math.sin(c)+6*math.cos(c)
    a=(1-t)**.70
    return (px*a+bx*(1-a),py*(1-t)+by*t)
# Añade el costado izquierdo expuesto al cerrar la silueta.
face=sample(E,0,math.pi)+sample(lambda t:B(math.pi,t),0,1)+sample(lambda a:B(a,1),math.pi,0)+sample(lambda t:B(0,t),1,0)
mf=mask(face,.7)
mfoot=mask([(x,y+11) for x,y in sample(lambda a:(422+87*math.cos(a),638+20*math.sin(a)),0,2*math.pi)],.85)
footv=154+27*np.exp(-((xx-382)/56)**2)-39*np.exp(-((xx-480)/40)**2)-24*np.exp(-((yy-663)/6)**2)+fib*1.4+mid*.045
wood=tinted(footv,np.asarray(mfoot))
t=np.clip((yy-403)/232,0,1)
light=31*np.exp(-((xx-(326+58*t))/(125-25*t))**2)
dark=29*np.exp(-((xx-(594-104*t))/(88-48*t))**2)
wash=178+light-dark-31*t**1.25+mid*.09+low*.12+fib*.92
wood=Image.alpha_composite(wood,tinted(wash,np.asarray(mf)*.96))
m,d,p=stroke_field(302)
for j in range(220):
    a=p.uniform(0,math.pi); b=p.uniform(.09,.36); rad=p.uniform(.79,.99); off=p.uniform(1,10)
    pencil(d,p,lambda t:(422+86*math.cos(a+b*t)*rad,642+19*math.sin(a+b*t)+off),p.uniform(.6,1.8),p.randrange(58,126),p.randrange(25,92))
wood=apply_marks(wood,m,mask([(x,y+11) for x,y in sample(lambda a:(422+87*math.cos(a),638+20*math.sin(a)),0,2*math.pi)],.85))
m,d,p=stroke_field(1953)
for j in range(1380):
    t0=p.uniform(.025,.997); c0=p.uniform(-.10,3.0); dc=p.uniform(.06,.39)
    dy=p.gauss(0,.009)
    dark=min(.95,max(.13,.25+.45*t0+.45*max(0,math.cos(c0))))
    pencil(d,p,lambda a:B(c0+a*dc,t0+a*dy+.008*math.sin(a*4.5+c0*2)),p.uniform(.75,2.3),p.randrange(45,111),int(p.uniform(34,112)*dark))
for j in range(410):
    t0=p.uniform(.04,.97); c0=p.uniform(0,3.14); dc=p.uniform(.05,.30)
    pencil(d,p,lambda a:B(c0+a*dc,t0-a*.02),p.uniform(.64,1.5),p.randrange(211,244),p.randrange(18,76))
for j in range(170):
    t0=p.uniform(.23,.98); c0=p.uniform(.11,1.85)
    pencil(d,p,lambda a:B(c0+a*.08,t0+a*.043),p.uniform(.55,1.3),p.randrange(71,112),p.randrange(23,66))
wood=apply_marks(wood,m,mf)
mrim=mask(sample(E,0,math.tau),.6)
interior=mask(sample(lambda a:E(a,.922),0,math.tau),.65)
u=((xx-cx)+(yy-cy)*.31)/242
v=((yy-cy)-(xx-cx)*.126)/90
vr=199+27*np.exp(-((u+.42)/.55)**2)-28*np.exp(-((v+.48)/.54)**2)-42*np.exp(-((u-.49)**2/.25+(v-.15)**2/.55))+low*.11+fib*.94
edge=197+18*(1-np.clip(v,0,1))-15*np.clip(u,0,1)+fib*.82+mid*.035
rim=tinted(edge,np.asarray(mrim)*.97)
rim=Image.alpha_composite(rim,tinted(vr,np.asarray(interior)*.985))
m,d,p=stroke_field(756)
for j in range(1110):
    a0=p.uniform(0,math.tau); rad=math.sqrt(p.uniform(.10,.85)); dtheta=p.uniform(.06,.34)
    gray=p.randrange(69,145) if p.random()<.77 else p.randrange(208,243)
    pencil(d,p,lambda t:E(a0+dtheta*t,rad+.013*math.sin(4*t+a0*3)),p.uniform(.72,2.05),gray,p.randrange(32,101))
rim=apply_marks(rim,m,interior)
m,d,p=stroke_field(157)
# Contornos discontinuos: la cara que recibe luz queda casi sin línea.
for j in range(164):
    a=p.uniform(-math.pi,math.pi); b=p.uniform(.05,.29); rad=p.choice([.92,.982,1.001])
    dark=.22+.78*(1+math.cos(a))*.5
    pencil(d,p,lambda t:E(a+t*b,rad+.004*math.sin(9*t+a*7)),p.uniform(.6,1.9),p.randrange(66,133),int((.45+.55*dark)*p.randrange(45,139)))
for at in [0,math.pi]:
    for j in range(73):
        t0=p.uniform(.012,.975)
        pencil(d,p,lambda a:B(at+p.uniform(-.002,.002),t0+a*.035),p.uniform(.62,1.42),p.randrange(60,125),int(p.uniform(17,91)*(.58 if at else .97)))
for j in range(44):
    a=p.uniform(.12,3.03)
    pencil(d,p,lambda t:(422+86*math.cos(a+t*.17),648+20*math.sin(a+t*.17)),p.uniform(.7,1.5),p.randrange(55,119),p.randrange(28,92))
ink=m.resize((W,H),Image.Resampling.LANCZOS)
layers=[("Papel",paper),("Sombras de apoyo",ground),("Casco y veta",wood),("Interior y canto",rim),("Contornos interrumpidos",ink)]
final=paper.copy()
for _,im in layers[1:]:
    final=Image.alpha_composite(final,im)
final.convert('RGB').save('C08_ESTUDIO_VETA.jpg',quality=93,optimize=True)
root=ET.Element('image',w=str(W),h=str(H),name='Cuenco de madera · estudio de veta',version='0.0.3')
stack=ET.SubElement(root,'stack')
with zipfile.ZipFile('C08_ESTUDIO_VETA.ora','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('mimetype','image/openraster',zipfile.ZIP_STORED)
    for i,(name,im) in reversed(list(enumerate(layers))):
        fn=f'data/layer{i}.png'
        ET.SubElement(stack,'layer',{'name':name,'src':fn,'x':'0','y':'0','opacity':'1.0','visibility':'visible','composite-op':'svg:src-over'})
        b=BytesIO(); im.save(b,'PNG'); z.writestr(fn,b.getvalue())
    z.writestr('stack.xml',ET.tostring(root,encoding='utf-8'))
    b=BytesIO();final.save(b,'PNG');z.writestr('mergedimage.png',b.getvalue())
