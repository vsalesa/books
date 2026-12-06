"""Ejercicio de transferencia: jarra de barro con luz desde la derecha."""
from io import BytesIO
import math, random, zipfile, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageChops
W,H,S=870,900,2
xx,yy=np.meshgrid(np.arange(W),np.arange(H))
rg=np.random.default_rng(863)
rr=random.Random(13793)
def noise(n):
    return np.asarray(Image.fromarray(rg.integers(10,247,(n,n),dtype=np.uint8)).resize((W,H),Image.Resampling.BICUBIC),float)-127
cloud,grain,fiber=noise(13),noise(125),rg.normal(0,1.8,(H,W))
def rgb(v,a=None,sep=1):
    return Image.fromarray(np.uint8(np.clip(np.stack([v+2.6*sep,v+.45*sep,v-3.1*sep,np.full(v.shape,255) if a is None else a],axis=2),0,255)),'RGBA')
def blank(): return Image.new('RGBA',(W,H))
paper=rgb(246+cloud*.043+grain*.020+fiber)
def cpts(q,loop=False):
    a=([q[-1]]+q+[q[0],q[1]]) if loop else ([q[0]]+q+[q[-1]])
    out=[]
    for i in range(len(a)-3):
        p,b,c,d=a[i:i+4]
        for j in range(10):
            t=j/10
            out.append(tuple(.5*(2*b[k]+(-p[k]+c[k])*t+(2*p[k]-5*b[k]+4*c[k]-d[k])*t*t+(-p[k]+3*b[k]-3*c[k]+d[k])*t*t*t) for k in (0,1)))
    out.append(q[0] if loop else q[-1])
    return out
def mask(q,blur=.53):
    im=Image.new('L',(W,H))
    ImageDraw.Draw(im).polygon(cpts(q,True),fill=255)
    return im.filter(ImageFilter.GaussianBlur(blur))
def mark(d,pts,g=75,a=100,w=1.5,soft=1):
    pts=cpts(pts)
    for i in range(len(pts)-1):
        p,t=pts[i],pts[i+1]; u=(i+.5)/(len(pts)-1)
        strength=(.37+.63*math.sin(math.pi*u)**.43)
        alpha=max(0,min(255,round(a*(.75+.25*strength)*rr.uniform(.88,1.10))))
        d.line([(p[0]*S,p[1]*S),(t[0]*S,t[1]*S)],(g+2,g,g-3,alpha),max(1,round(w*S*(strength if soft else 1))))
def ink(bg,fn,ma=None):
    im=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(im);fn(d)
    im=im.resize((W,H),Image.Resampling.LANCZOS)
    if ma is not None: im.putalpha(ImageChops.multiply(im.getchannel('A'),ma))
    return Image.alpha_composite(bg,im)
def merge(a,b): return Image.alpha_composite(a,b)
def ell(cx,cy,rx,ry,shear=0,steps=80):
    return [(cx+rx*math.cos(t),cy+ry*math.sin(t)+shear*math.cos(t)) for t in (math.tau*i/steps for i in range(steps))]
def g(cx,cy,rx,ry):
    return np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2))
def form(bg,q,value,lights=(),shade=(),texture=.78,slope=(1,.3),density=.55,sep=1):
    ma=mask(q); a=np.asarray(ma)
    v=value+cloud*.065+grain*.053+fiber*.78
    for cx,cy,rx,ry,amt in lights: v+=amt*g(cx,cy,rx,ry)
    for cx,cy,rx,ry,amt in shade: v-=amt*g(cx,cy,rx,ry)
    im=rgb(v,a*(.91+.08*texture),sep)
    x0,y0,x1,y1=ma.getbbox()
    def work(d):
        for j in range(round((x1-x0)*(y1-y0)*density*.020)):
            x=rr.uniform(x0,x1); y=rr.uniform(y0,y1)
            ln=rr.uniform(3,13)
            dx,dy=slope
            op=rr.randrange(10,70)*texture*(.52+.46*(x-x0)/max(1,x1-x0))
            mark(d,[(x,y),(x+ln*dx*.51,y+ln*dy*.51+rr.uniform(-1,1)),(x+ln*dx,y+ln*dy)],rr.randrange(65,154),op,rr.uniform(.55,1.55))
    return merge(bg,ink(im,work,ma))
def lines(bg,fragments):
    return ink(bg,lambda d:[mark(d,p,c,a,w) for p,c,a,w in fragments])
ground=rgb(82+grain*.064,41*g(378,735,195,28)+117*g(427,715,98,8)+59*g(308,723,125,20))
def soil(d):
    for j in range(1600):
        x=rr.gauss(406,149);y=rr.gauss(732,33);ln=rr.uniform(3,19)
        mark(d,[(x,y),(x+ln*.5,y+rr.uniform(-1,1)),(x+ln,y+rr.uniform(-1,2))],rr.randrange(88,153),rr.uniform(8,40),rr.uniform(.58,1.3))
ground=ink(ground,soil)
# La silueta se dibuja antes de sombrear. El asa queda detrás del cuerpo, al otro lado de la luz.
handle=[(367,347),(311,313),(254,325),(225,360),(223,422),(248,481),(288,518),(341,543),(339,515),(294,486),(266,446),(254,408),(258,365),(282,346),(312,351),(357,373)]
hm=mask(handle)
# Sombrear la sección del asa: la cara que se curva hacia el hueco recibe luz de la derecha.
hd=133+54*g(279,383,42,45)+41*g(328,348,58,18)+20*g(278,474,33,49)-44*g(226,407,27,83)-37*g(300,505,42,37)+cloud*.072+grain*.061+fiber*.85
pot=rgb(hd,np.asarray(hm)*.96,2)
def handle_marks(d):
    belt=cpts([(353,354),(306,330),(266,338),(241,370),(239,414),(260,464),(306,510),(335,522)])
    for j in range(500):
        i=rr.randrange(len(belt)-3); x,y=belt[i]; a,b=belt[i+3]; vx,vy=a-x,b-y
        tx,ty=rr.gauss(0,7),rr.gauss(0,6); L=rr.uniform(.7,1.9)
        mark(d,[(x+tx,y+ty),(x+tx+vx*.5*L,y+ty+vy*.5*L),(x+tx+vx*L,y+ty+vy*L)],rr.choice([64,89,113,193,221]),rr.uniform(10,78),rr.uniform(.59,1.4))
    mark(d,[(237,384),(232,410),(236,431),(250,453),(268,483)],72,77,2.1)
    mark(d,[(267,350),(259,360),(252,376),(252,393),(257,416)],211,112,3.8)
    mark(d,[(276,346),(291,341),(311,346),(327,354)],214,106,2.1)
    mark(d,[(253,432),(264,453),(287,479),(305,491)],172,86,2.7)
pot=ink(pot,handle_marks,hm)
shape=[(365,270),(363,325),(349,378),(317,410),(288,453),(275,519),(277,578),(302,639),(341,684),(393,703),(457,708),(519,694),(564,662),(590,618),(598,560),(593,510),(572,465),(542,429),(510,402),(486,362),(482,313),(481,268)]
foot=ell(435,699,99,19,-2)
pot=form(pot,foot,142,[(482,691,68,17,51)],[(390,707,75,14,49)],1,(1,.03),1,2)
fm=mask(shape)
tone=161+61*g(513,491,136,208)+29*g(478,337,45,87)-47*g(303,517,99,151)-26*g(398,643,164,101)+20*g(335,606,46,74)+13*g(421,457,70,111)-23*g(354,348,15,34)-17*g(294,504,17,28)+cloud*.072+grain*.068+fiber*1.14
pot=merge(pot,rgb(tone,np.asarray(fm)*.96,2))
def clay(d):
    for j in range(4000):
        x=rr.uniform(277,598); y=rr.uniform(269,705);ln=rr.uniform(2,20)
        slope=.13*(x-435)/160
        dark=1-.55*math.exp(-((x-525)/110)**2)
        mark(d,[(x,y),(x+ln*.5,y+ln*slope*.5+rr.uniform(-.45,.45)),(x+ln,y+ln*slope)],rr.choice([60,81,105,143,201,218]),rr.uniform(14,104)*dark,rr.uniform(.56,1.67))
    for j in range(1350):
        x=rr.uniform(278,600);y=rr.uniform(279,707)
        ln=rr.uniform(.5,2)
        mark(d,[(x,y),(x+ln,y+.35)],rr.choice([57,71,98,137,202,225]),rr.uniform(30,123),rr.uniform(.55,1.77))
pot=ink(pot,clay,fm)
# Estrías bajas de torno: pocas, apagadas e interrumpidas; no vetas de madera.
pot=lines(pot,[
 ([(314,606),(360,627),(422,637),(476,631)],90,82,1.9),
 ([(330,637),(376,653),(435,660),(502,653),(544,642)],85,77,1.45),
 ([(372,402),(397,410),(438,415),(470,414),(508,409)],99,66,1.45),
 ([(378,373),(409,380),(441,381),(478,377)],78,86,1.62),
 ([(383,372),(425,377),(476,373)],222,75,1.2),
 ([(366,326),(365,344),(361,363)],75,70,1.5),
 ([(292,480),(281,522),(281,572),(295,616),(321,655)],72,100,2.4),
 ([(340,681),(386,701),(431,706),(484,702),(530,687)],68,117,1.9),
 ([(573,466),(583,498),(589,537)],130,77,1.4)])
mouth=ell(421,267,66,22,-4); cavity=ell(421,265,54,15,-3)
rim=form(blank(),mouth,172,[(462,254,51,15,51)],[(380,276,54,21,32)],.95,(1,.1),.8,2)
rim=form(rim,cavity,88,[(449,255,36,13,39)],[(399,270,42,18,24)],1,(1,.18),1,1.8)
rim=lines(rim,[(mouth[41:72],85,141,2.0),(mouth[7:31],71,120,2.2),(cavity[42:72],57,138,1.85), ([(424,282),(446,278),(466,274),(479,267)],226,114,1.75)])
layers=[("Papel",paper),("Sombra de contacto",ground),("Jarra y asa",pot),("Borde y hueco",rim)]
out=paper.copy()
for _,im in layers[1:]:out=merge(out,im)
out.convert('RGB').save('ESCUELA_DIBUJO_JARRA.jpg',quality=93,optimize=True)
doc=ET.Element('image',w=str(W),h=str(H),name='Escuela de dibujo · jarra de barro',version='0.0.3'); st=ET.SubElement(doc,'stack')
with zipfile.ZipFile('ESCUELA_DIBUJO_JARRA.ora','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('mimetype','image/openraster',zipfile.ZIP_STORED)
    for j,(name,im) in reversed(list(enumerate(layers))):
        fn=f'data/layer{j}.png';ET.SubElement(st,'layer',{'name':name,'src':fn,'x':'0','y':'0','opacity':'1.0','visibility':'visible','composite-op':'svg:src-over'})
        b=BytesIO();im.save(b,'PNG');z.writestr(fn,b.getvalue())
    z.writestr('stack.xml',ET.tostring(doc,encoding='utf-8')); b=BytesIO();out.save(b,'PNG');z.writestr('mergedimage.png',b.getvalue())
