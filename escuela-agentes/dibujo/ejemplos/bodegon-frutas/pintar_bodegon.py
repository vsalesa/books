"""Original still-life study. Draws procedural shapes and marks, no source pixels."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from scipy.ndimage import gaussian_filter
import sys
W,H=1100,830
Y,X=np.mgrid[:H,:W].astype(float)
rng=np.random.default_rng(1284)
color_rng=np.random.default_rng(1748)
def smooth(a,b,z):
    t=np.clip((z-a)/(b-a),0,1); return t*t*(3-2*t)
def ga(x,y,w,h):
    return np.exp(-.5*((X-x)**2/w**2+(Y-y)**2/h**2))
def grad_noise(sy,sx):
    n=gaussian_filter(rng.normal(size=(H,W)),(sy,sx));return n/(n.std()+1e-8)
def v(color):
    return np.array(color)[None,None,:]
grain=grad_noise(.44,.55)
paper=grad_noise(15,21)
def veil(a,color,m):
    m=np.clip(m,0,1)[...,None];return a*(1-m)+v(color)*m
bg=np.broadcast_to(v((207,192,166)),(H,W,3)).astype(float).copy()
bg+=((-22*ga(961,574,425,390)+24*ga(307,55,327,430)+1.4*paper+1.25*grain))[...,None]
horizon=508+.057*X
table=smooth(-4,8,Y-horizon)
bg=veil(bg,(169,143,112),table*.76)
wood=(grad_noise(1.7,30)+.35*grad_noise(.68,11))*table
bg+=(wood*.9)[...,None]
# Cloth enters the picture from below, not from either painted composition.
cloth=Image.new("L",(W,H)); d=ImageDraw.Draw(cloth)
d.polygon([(90,830),(127,755),(147,739),(180,725),(209,707),(231,691),(269,665),(288,654),(314,649),(336,640),(355,623),(394,611),(409,599),(432,599),(451,588),(484,580),(540,583),(570,589),(588,601),(608,608),(637,623),(655,642),(674,656),(694,686),(707,697),(727,748),(751,783),(789,830)],fill=255)
C=np.asarray(cloth.filter(ImageFilter.GaussianBlur(2)))/255
cloth_base=v((215,201,171))+np.zeros_like(bg)
fold=np.zeros_like(Y)
for pos,slope,width,depth in [(276,-.65,26,12),(379,-.55,20,19),(484,-.40,17,14),(567,-.22,29,25),(617,.12,16,14),(668,.39,25,11)]:
    xx=X-(pos+slope*(Y-656));env=ga(pos,712,170,113)
    fold+=env*depth*(np.exp(-.5*(xx/width)**2)-.82*np.exp(-.5*((xx-1.42*width)/(width*.62))**2))
cloth_base+=(fold+.9*grain+1.4*grad_noise(1.4,4)+.44*np.sin((Y+fold*.3)*2.1))[...,None]
# Shadow follows the cloth edge on the table; fabric folds run across the weave.
cshadow=np.roll(gaussian_filter(C,5),(5,8),axis=(0,1))
cshadow[:7]=0; cshadow[:,:10]=0
bg=veil(bg,(87,64,43),.34*cshadow*(1-C))
cloth_base+=(.61*np.cos((X+fold*.65)*2.1)+.52*np.cos((Y+fold*.21)*2.4))[...,None]
bg=bg*(1-C[...,None])+cloth_base*C[...,None]
# Broad projected shadows, sharp anchors reserved for the actual contacts.
for x,y,width,height,a in [(586,566,103,23,.32),(451,655,98,23,.37),(721,633,101,25,.32),(394,648,50,5,.65),(685,630,43,6,.63),(533,563,43,6,.58)]:
    bg=veil(bg,(73,61,51),a*ga(x,y,width,height))
def fruit(c,kind,x,y,rx,ry,angle,pigment):
    theta=np.deg2rad(angle); dx=X-x;dy=Y-y
    U=(dx*np.cos(theta)+dy*np.sin(theta))/rx; V=(dy*np.cos(theta)-dx*np.sin(theta))/ry
    # Relative width by height and independent local deviations in the silhouette.
    if kind=='apple':
        width=1.02+.06*np.tanh(-2*V)-.073*np.exp(-((V-.7)/.24)**2)
        VV=V-.215*np.exp(-((U+.025)/.23)**2)*smooth(.30,.91,-V)
    elif kind=='pear':
        width=.90+.26*np.tanh(2.45*(V+.21))-.036*np.sin(9*V)
        VV=V+.032*np.sin(7*U)
    else:
        width=.99-.12*np.abs(V)**1.5
        VV=V-.032*np.cos(5*U)
    u=U/width; vv=VV
    rho=np.hypot(u,vv);phi=np.arctan2(vv,u)
    wave=.014*np.sin(3*phi+.8)+.009*np.sin(7*phi)+.0045*np.sin(13*phi+1.2)
    if kind=='lemon':
        wave+=.08*np.exp(-((np.cos(phi)+1)/.095)**2)+.052*np.exp(-((np.cos(phi)-1)/.072)**2)
    rr=rho/(1+wave)
    mask=1-smooth(.982,1.005,rr)
    z=np.sqrt(np.clip(1-rr**2,0,1))
    # One shared upper-left light. A reflected halftone keeps dark surfaces from looking cut out.
    diffuse=np.clip(-.55*u-.54*vv+.64*z,0,1)
    lift=np.clip(.39*u+.29*vv+.25*z,0,1)
    intensity=.43+.53*diffuse+.095*lift
    broad=grad_noise(4,6); mottled=grad_noise(1.6,2.4)
    # First paint colour intrinsic to the skin, before applying one shared light.
    local=np.broadcast_to(v(pigment),(H,W,3)).copy().astype(float)
    cloud=gaussian_filter(color_rng.normal(size=(H,W)),(15,13))
    cloud=cloud/(cloud.std()+1e-8)
    def stain(color,weight,cx,cy,sw,sh):
        nonlocal local
        field=ga(cx,cy,sw,sh)*np.clip(.77+.21*cloud+.055*broad,0,1.18)
        local=veil(local,color,weight*field)
    if kind=='apple':
        stain((235,177,70),.96,x-48,y+31,41,85)
        stain((153,171,66),.87,x+36,y-58,35,27)
        stain((152,40,32),.58,x+52,y+53,48,41)
        # Fine russet streaks run around the curved surface rather than screen-vertical.
        streak=.5+.5*np.sin(34*u+6*vv*vv+cloud*.48)
        local=veil(local,(145,60,44),.17*streak*ga(x-14,y+3,88,84))
    elif kind=='pear':
        stain((232,185,69),.93,x-45,y+12,42,71)
        stain((114,148,58),.89,x+17,y-49,34,63)
        stain((155,96,59),.74,x+64,y+34,39,44)
        stain((204,130,73),.52,x-24,y-37,29,36)
    else:
        stain((170,174,70),.82,x-68,y+3,25,26)
        stain((251,220,75),.94,x-19,y-27,45,30)
        stain((174,126,56),.48,x+49,y+32,36,22)
    # Smaller diffuse highlights in the matte fruit; never the same white dot everywhere.
    colors=local*intensity[...,None]
    colormod=v((7,3,-4))*diffuse[...,None]+v((-4,1,7))*(1-diffuse)[...,None]
    colors+=colormod
    colors+=(2.3*broad+1.6*grain+1.6*mottled)[...,None]
    if kind=='lemon':
        colors-=(np.clip(mottled-.64,0,2.2)*5.0)[...,None]
    shine=ga(x-.37*rx,y-.35*ry,.22*rx,.19*ry)*diffuse
    hot=ga(x-.39*rx,y-.43*ry,.087*rx,.064*ry)*diffuse
    colors=veil(colors,(234,207,148),shine*(.19 if kind=='lemon' else .28))
    colors=veil(colors,(255,239,197),hot*(.15 if kind=='lemon' else (.52 if kind=='apple' else .28)))
    # A few broken pits: brown oxidized skin, almost dark core and a lit lip.
    # Centres are deliberate and vary in size, spacing and shape.
    pits={'apple':[(x+47,y+35,5.4,3.8)],
          'pear':[(x+25,y+32,6.6,4.0),(x+34,y+39,2.4,1.8)],
          'lemon':[(x+41,y+10,4.1,2.7)]}
    for px,py,ax,ay in pits[kind]:
        xx=(X-px)/ax; yy=(Y-py)/ay
        angle=np.arctan2(yy,xx)
        r=np.hypot(xx,yy)/(1+.17*np.sin(3*angle+.8)+.09*np.cos(5*angle))
        colors=veil(colors,(126,83,47),.51*(1-smooth(.34,1.47,r)))
        colors=veil(colors,(50,36,27),.81*(1-smooth(.15,.83,r)))
        lip=(smooth(.57,.84,r)*(1-smooth(.94,1.27,r)))*smooth(-.2,.9,xx+yy)
        colors=veil(colors,(193,145,86),.31*lip)
    # Keep the illuminated shoulder visible, and add sparse drawing marks grouped by plane.
    shoulder=np.clip(.20+diffuse,0,1)*ga(x-28,y-27,rx*.75,ry*.65)
    colors=veil(colors,(234,207,146),.09*shoulder)
    if kind=='apple':
        colors=veil(colors,(77,48,29),.48*ga(x+9,y-ry*.755,17,5))
    marks=Image.new("L",(W,H)); pen=ImageDraw.Draw(marks)
    for i in range(830 if kind!='lemon' else 540):
        xx=rng.integers(x-rx-12,x+rx+12); yy=rng.integers(y-ry-12,y+ry+12)
        if mask[yy,xx] < .90 or diffuse[yy,xx] > .89: continue
        if kind=='lemon':
            k=rng.choice([1,1,1,2]); pen.ellipse((xx,yy,xx+k,yy+1),fill=int(rng.integers(10,36)))
        else:
            q=int(rng.integers(2,7)); direction=(xx-x)/rx
            pen.line((xx,yy,xx+direction*q*.63-.36*q,yy+q),fill=int(rng.integers(8,33)),width=1)
    colors=veil(colors,(84,66,34),np.asarray(marks.filter(ImageFilter.GaussianBlur(.38)))/255)
    c=c*(1-mask[...,None])+colors*mask[...,None]
    if kind in ('apple','pear'):
        # Short irregular stem with one fine lit plane; different lean per fruit.
        tx,ty=(x+10,y-ry*.75) if kind=='apple' else (x+int(np.tan(theta)*ry),y-ry*.99)
        stem=Image.new("RGBA",(W,H));d=ImageDraw.Draw(stem)
        tips=[(tx+3,ty+3),(tx-1,ty-4),(tx+3,ty-18),(tx+6,ty-28),(tx+2,ty-29),(tx-4,ty-17),(tx-6,ty-5),(tx-3,ty+4)]
        d.polygon(tips,fill=(81,58,40,239))
        d.line([(tx-4,ty-4),(tx-2,ty-15),(tx+3,ty-27)],fill=(175,133,77,184),width=2)
        s=np.asarray(stem.filter(ImageFilter.GaussianBlur(.62)));alpha=s[...,3:]/255
        c=c*(1-alpha)+s[...,:3]*alpha
    return c
bg=fruit(bg,'apple',524,463,114,106,-3,(215,84,48))
bg=fruit(bg,'pear',383,521,103,135,13,(184,166,68))
bg=fruit(bg,'lemon',671,572,98,60,-11,(229,187,57))
# Tinted paper tooth and wash modulation shared by all planes, without using reference files.
pigment=(.83*grain+.51*grad_noise(2.2,3.8))*np.clip((233-bg.mean(axis=2))/94,.28,1.3)
bg+=pigment[...,None]
im=Image.fromarray(np.uint8(np.clip(bg,0,255)))
im=im.crop((86,145,1014,830))
im.save(sys.argv[1] if len(sys.argv)>1 else 'BODEGON_ESTUDIO.jpg',quality=94,optimize=True)
