"""Original still-life study. Draws procedural shapes and marks, no source pixels."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from scipy.ndimage import gaussian_filter
import os
import sys
SOLO_ENTORNO = os.getenv("BODEGON_SOLO_ENTORNO") == "1"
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
# Limewash has short, grouped scumbles at different scales. No wall-wide blur or sharpen.
wall_rng=np.random.default_rng(601)
stucco=gaussian_filter(wall_rng.normal(size=(H,W)),(1.0,1.8));stucco/=stucco.std()
stucco_bank=ga(190,414,134,96)+.68*ga(772,283,178,109)+.42*ga(537,202,134,64)
bg+=(stucco_bank*(2.5*stucco+4.0*np.clip(stucco-.92,0,1.0))*(1-table))[...,None]
for cx,cy,sx,sy,a in [(177,427,56,35,-5),(797,356,77,32,-5),(848,322,35,34,4),(288,257,65,41,4),(658,231,69,44,-4)]:
    bg+=(a*ga(cx,cy,sx,sy)*np.clip(.77+.21*paper+.12*stucco,0,1.3)*(1-table))[...,None]
wall=Image.new("L",(W,H)); pen=ImageDraw.Draw(wall)
for cx,cy,number in [(192,391,95),(813,348,114),(574,232,42)]:
    for _ in range(number):
        px=int(wall_rng.normal(cx,64)); py=int(wall_rng.normal(cy,36))
        ln=int(wall_rng.integers(1,7))
        pen.line((px,py,px+ln,py-1),fill=int(wall_rng.integers(20,82)),width=1)
bg=veil(bg,(132,109,91),np.asarray(wall)/255*.40*(1-table))
# Perspective and broad value first; grain lines must belong to the tabletop plane.
wood_noise=grad_noise(1.7,30)
wood_fine=grad_noise(.68,11)
depth=np.clip((Y-horizon)/(H-horizon),0,1.3)
radial=Y-horizon-.045*(X-560)*(depth-.24)
wood_domain=radial/(.72+.66*depth)
warp=6*np.sin((X+172)/201)+3.5*np.sin((X-180)/88+depth*.7)
phase=wood_domain+warp+3.1*wood_noise
wood_base=12*ga(258,625,236,99)-17*ga(966,715,220,165)
bg=veil(bg,(119,86,59),table*.30)
bg+=(table*(wood_base+3.5*wood_noise+1.6*wood_fine+
           (1.3*np.sin(phase*.73)+1.85*np.sin(phase*.35+.45))*smooth(.08,.84,depth)))[...,None]
# Broken elongated passages, not uniform parallel rules.
for x0,y0,spread,tone,slope in [(191,695,84,-10,.047),(916,689,71,-9,.045),
                                (928,764,100,8,.073),(960,796,70,-7,.073),(183,623,80,7,.051)]:
    dx=X-x0
    d=Y-y0-dx*slope-2.8*np.sin(dx/52)-1.2*wood_noise
    stroke=np.exp(-.5*((dx/spread)**2+(d/2.1)**2))
    broken=np.clip(.54+.30*wood_noise+.19*wood_fine,0,1)
    bg+=(tone*table*stroke*broken)[...,None]
# Draw short broken fibers with unequal starts, taper and perspective convergence.
wood_mask=Image.new("L",(W,H)); wood_glint=Image.new("L",(W,H))
wp=ImageDraw.Draw(wood_mask); wg=ImageDraw.Draw(wood_glint)
mr=np.random.default_rng(6337)
for cx,cy,sx,sy,number in [(201,684,87,42,235),(907,722,105,61,420),(866,585,83,27,120),(171,793,80,31,116)]:
    for _ in range(number):
        x0=mr.normal(cx,sx);y0=mr.normal(cy,sy)
        if not (90<x0<1014 and 508+.057*x0+26<y0<H): continue
        p=(y0-508-.057*x0)/330
        length=mr.uniform(2,34)*(.47+p)
        bend=mr.uniform(-1.5,1.5)
        coords=[(x0,y0),(x0+length*.43,y0+length*.026+bend*.62),(x0+length,y0+length*.069+bend)]
        wp.line(coords,fill=int(mr.uniform(17,108)),width=1)
        if mr.random()<.30:
            wg.line([(x+.4,y+1.4) for x,y in coords[1:]],fill=int(mr.uniform(26,79)),width=1)
bg=veil(bg,(78,56,40),table*np.asarray(wood_mask)/255*.55)
bg=veil(bg,(215,178,134),table*np.asarray(wood_glint)/255*.48)
# Two tapered figure lines and an eye in one board, following its own grain.
dyk=Y-(727+.075*(X-912)+2.2*np.sin((X-911)/37))
r0=np.hypot((X-920)/36,dyk/7.5)
r1=np.hypot((X-921)/69,(dyk-1.6)/12)
interruption=np.clip(.73+.24*wood_noise,0,1)
figure=(np.exp(-.5*((r0-.78)/.19)**2)*7.0+np.exp(-.5*((r1-.76)/.13)**2)*5.5)*interruption
bg+=(table*(-figure+4.0*np.exp(-.5*((r0-1.09)/.14)**2)))[...,None]
# One board joint, visible mainly at the far right and subdued near the linen.
joint=Y-(750+.074*(X-900)+.9*np.sin((X-668)/31))
exposure=smooth(752,879,X)*(.58+.42*ga(957,767,88,41))
bg+=(table*exposure*(-10*np.exp(-.5*(joint/1.05)**2)+4.8*np.exp(-.5*((joint-2.2)/1.25)**2)))[...,None]
# Dark, worn hardwood. The broad glints follow individual boards rather
# than making the entire surface uniformly bright or uniformly scratched.
rust=.5+.5*np.tanh(wood_noise*.71)
bg=veil(bg,(76,48,32),table*(.56+.13*rust))
board_y=Y-(644+.066*(X-560)+1.4*np.sin((X-225)/87))
board_join=np.exp(-.5*((board_y)/1.50)**2)*(.6+.4*np.tanh(wood_fine)**2)
bg=veil(bg,(43,30,24),.38*board_join*table)
bg=veil(bg,(159,104,61),.22*np.exp(-.5*((board_y-3.1)/2.6)**2)*table)
for cx,cy,sx,sy,amp in [(180,694,119,15,16),(922,646,131,12,12),
                        (896,733,72,17,14),(255,604,125,10,8)]:
    glo=ga(cx,cy,sx,sy)*np.clip(.65+.37*wood_noise,.09,1.3)
    bg+=(table*amp*glo)[...,None]*v((1,.78,.62))
bg=veil(bg,(59,36,26),.34*table*np.asarray(wood_mask)/255)
bg=veil(bg,(153,102,67),.36*table*np.asarray(wood_glint)/255)
# The tabletop has thickness: make the overhang readable before any cloth.
front_edge=755+.073*(X-550)+.8*np.sin((X-270)/224)
depth_front=Y-front_edge
front=smooth(-1.0,1.4,depth_front)
lip=smooth(-1.6,.15,depth_front)*(1-smooth(2.1,5.6,depth_front))
face_wood=v((76,48,32))+np.zeros_like(bg)
face_wood+=((-16*ga(1050,832,160,103)+10*ga(208,815,240,94)+
             .88*wood_noise+1.3*wood_fine-12*smooth(8,63,depth_front)))[...,None]
bg=bg*(1-front[...,None])+face_wood*front[...,None]
bg=veil(bg,(158,109,66),.48*lip)
bg=veil(bg,(65,44,32),.34*front*np.exp(-.5*((depth_front-12)/5.2)**2))
# Construct the tapete by its two curved borders and bends, then warp the weave.
from scipy.interpolate import PchipInterpolator
ys=[589,605,627,646,670,700,721,738,754,769,787,800,819,830]
left=PchipInterpolator(ys,[480,443,380,348,306,275,250,242,248,255,270,251,237,251])(np.clip(Y,ys[0],ys[-1]))
right=PchipInterpolator(ys,[488,552,601,628,665,696,708,713,716,704,689,692,686,679])(np.clip(Y,ys[0],ys[-1]))
edge=np.minimum(X-left,right-X)
C=smooth(-1.3,1.6,edge)*smooth(589,598,Y)
cloth_base=v((215,201,171))+np.zeros_like(bg)
# Main masses, not parallel decorative stripes. One oblique ridge rests on the top;
# around the fixed wood edge two folds turn downward into vertical falls.
linen_noise=grad_noise(1.4,4)
fall=depth_front
turned=smooth(-7,10,fall)
u1=X-(377+.51*fall-.0018*fall*fall)
u2=X-(618-.42*fall+.0017*fall*fall)
left_valley=np.exp(-.5*(u1/np.where(u1<0,8.5,26.5))**2)*smooth(-6,13,fall)
right_valley=np.exp(-.5*(u2/np.where(u2<0,22.,8.5))**2)*smooth(-1,23,fall)
# Construct height before lighting. The broader ridge runs out from under
# the dish, splits at the table edge and settles into two unequal hanging folds.
t1=Y-(683+.39*(X-414)+.0015*(X-414)**2)
t2=Y-(722-.20*(X-548)-.0018*(X-548)**2)
top_height=(11.8*ga(427,715,98,93)*np.exp(-.5*(t1/13.6)**2)
           +7.2*ga(609,737,102,56)*np.exp(-.5*(t2/10.3)**2))
hang_height=(12*ga(332,797,32,93)+21.0*ga(487,813,44,106)
             +9.2*ga(661,821,33,96)-7.4*left_valley-5.3*right_valley)
height=(top_height*(1-turned)+hang_height*turned)*smooth(0,23,edge)
dy,dx=np.gradient(height)
# High-left lamp; tighten the shadow on the back of each raised ridge.
n=np.sqrt(1+dx*dx+dy*dy)
top_light=(.83-.34*dx-.44*dy)/n
hang_light=(.63-.48*dx-.29*dy)/n
fold=(top_light-.83)*81*(1-turned)+((hang_light-.63)*121-29)*turned
fold-=24*left_valley+24*right_valley
fold-=ga(427,714,99,66)*smooth(4,22,edge)*19*np.exp(-.5*((t1-14)/6)**2)
bend=fall-(6.5*ga(430,755,55,30)-4.5*ga(555,755,41,27)+6*ga(669,759,31,28))
crease=(11*np.exp(-.5*((bend+1.6)/3.8)**2)-28*np.exp(-.5*((bend-8)/6.7)**2))
fall_breaks=(1-.92*ga(390,759,27,19))*(1-.79*ga(615,763,26,20))*(1-.57*ga(522,762,39,22))
crease*=smooth(7,28,edge)*fall_breaks
cloth_base+=(fold+crease+1.1*grain+1.7*linen_noise)[...,None]
# Cloth on the wood: short dark contact plus a softer shadow in the light direction.
cast=np.roll(gaussian_filter(C,5),(5,9),axis=(0,1))
cast[:7]=0; cast[:,:10]=0
contact=np.exp(-.5*((edge+1.7)/2.3)**2)*smooth(598,632,Y)*(edge<0)
bg=veil(bg,(65,49,38),(.39*cast*(1-C)+.25*contact)*(.88+.12*front))
# The hem follows the curves; paint a lost edge at the bottom, not a crisp outline.
hem=(smooth(2,4,edge)*(1-smooth(5.2,9,edge)))*smooth(612,653,Y)
u=X+5.0*dx+.15*height+1.14*linen_noise
w=Y+5.8*dy+.82*height+1.1*linen_noise
# Woven threads alternate at crossings. Texture grows toward the foreground
# and bends with folds; the warp and weft are not two printed lines.
foot_y=np.clip((Y-600)/230,0,1)
a0=u*.162+ .0016*(Y-667)*(X-500)*-.09+.025*linen_noise
b0=w*.198+.00042*(Y-667)**2+.028*linen_noise
ua=np.sin(np.pi*a0); ub=np.sin(np.pi*b0)
warp0=np.exp(-((ua)/.53)**2)
weft0=np.exp(-((ub)/.48)**2)
over=(1+np.cos(np.pi*(np.floor(a0+.5)+np.floor(b0+.5))))/2
sel=np.clip(.40+.31*ga(384,741,188,77)+.25*ga(595,816,77,65)+.18*linen_noise,0,1)
weave=(15.4*warp0*(.28+.72*over)-12.8*weft0*(.33+.67*(1-over)))*smooth(601,780,Y)*sel
cloth_base=veil(cloth_base,(173,154,120),.12*foot_y*(1-smooth(5,13,edge)))
cloth_base+=(weave*np.clip(.63+.014*fold,.18,1.22))[...,None]
# Narrow woven edge band: intermittent fibers inside the hem, following
# the same material coordinate rather than a second graphic outline.
hem_weave=(smooth(10,14,edge)*(1-smooth(21,27,edge)))*smooth(640,798,Y)
hem_weave*=np.clip(.47+.25*linen_noise+.28*warp0,0,1.05)
cloth_base=veil(cloth_base,(146,120,91),.22*hem_weave)
# One broad diagonal break in the front plane, with an irregular, shorter ridge.
front=Y-(791-.26*(X-477)+.0017*(X-477)**2)
short=ga(445,790,89,51)*smooth(11,30,edge)
block=short*(9*np.exp(-.5*((front+5.0)/6.3)**2)-12*np.exp(-.5*((front-3.8)/8.7)**2))
cloth_base+=block[...,None]

# Loose threads and tiny woven runs: redistribute, do not add uniform grain.
fibers=Image.new("L",(W,H)); fp=ImageDraw.Draw(fibers)
for cx,cy,num in [(284,771,600),(499,706,410),(615,791,490)]:
    for _ in range(num):
        xx=int(mr.normal(cx,51)); yy=int(mr.normal(cy,39))
        if not (2<xx<W-8 and 2<yy<H-8 and C[yy,xx]>.98): continue
        length=int(mr.choice((2,2,3,4,5,7)))
        slope=(fold[yy+2,xx]-fold[yy-2,xx])*.17
        if mr.random()<.58:
            end=(xx+length,yy+min(2,max(-2,slope*length)))
        else:
            end=(xx+min(2,max(-2,-slope*length)),yy+length)
        fp.line(((xx,yy),end),fill=int(mr.integers(16,87)),width=1)
cloth_base=veil(cloth_base,(146,124,91),np.asarray(fibers)/255*.50)
# The hem occasionally catches light as a run of unequal stitch lengths.
stitches=Image.new("L",(W,H)); sp=ImageDraw.Draw(stitches)
for edges in (left,right):
    for yy in sorted(mr.integers(642,827,65)):
        side=1 if edges is left else -1
        xx=edges[yy,0]+4*side
        ln=int(mr.integers(1,4))
        sp.line((xx,yy,edges[yy+ln,0]+4*side,yy+ln),fill=int(mr.integers(25,112)),width=1)
cloth_base=veil(cloth_base,(153,128,95),np.asarray(stitches)/255*.59)
cloth_base=veil(cloth_base,(146,120,91),hem*(.16+.11*np.tanh(linen_noise)+.08*np.tanh(fold*.12)))
cloth_base=veil(cloth_base,(242,224,193),smooth(7,9,edge)*(1-smooth(10,12,edge))*.19*smooth(636,710,Y)*np.clip(.30+fold*.042+.14*linen_noise,0,1.1))
bg=bg*(1-C[...,None])+cloth_base*C[...,None]
def fruit(c,kind,x,y,rx,ry,angle,pigment,contour_only=False):
    theta=np.deg2rad(angle); dx=X-x;dy=Y-y
    U=(dx*np.cos(theta)+dy*np.sin(theta))/rx; V=(dy*np.cos(theta)-dx*np.sin(theta))/ry
    control_u = None
    # Relative width by height and independent local deviations in the silhouette.
    if kind=='apple':
        width=1.02+.048*np.tanh(-2*V)-.041*np.exp(-((V-.76)/.36)**2)
        # The stem recess is mostly a change of plane within the fruit.
        VV=V-.078*np.exp(-((U+.015)/.39)**2)*smooth(.37,.95,-V)
    elif kind=='pear':
        width=.89+.24*np.tanh(2.06*(V+.20))+.029*np.exp(-((V+.64)/.31)**2)
        control_u=U/width
        control_v=V+.022*U+.015*U*U
        # Bowl-shaped body; three distinct upper regions rather than an overall wobble:
        # transition through a shoulder, a pinched neck, then the short cap at the stem.
        neck=np.exp(-((V+.69)/.155)**2)*smooth(.26,.46,-V)
        shoulder=np.exp(-((V+.37)/.19)**2)*smooth(.18,.28,-V)
        bend, pinch_l, pinch_r, bump=.035,.076,.13,.024
        width+=shoulder*bump*(.72+.28*np.tanh(U*5))
        width-=neck*(pinch_l+(pinch_r-pinch_l)*smooth(-.2,.2,U))
        U-=bend*neck
        VV=V+.022*U+.015*U*U
    else:
        width=.99-.12*np.abs(V)**1.5
        # Broader body away from the stem, with a tighter shoulder on the
        # stem side and a low, blunt nipple at the opposite end.
        cross=.99+.075*np.exp(-((U+.30)/.54)**2)-.112*smooth(.28,.99,U)
        VV=(V-.032*np.cos(5*U)-.035*U)/cross
    u=U/width; vv=VV
    rho=np.hypot(u,vv);phi=np.arctan2(vv,u)
    wave=(.014*np.sin(3*phi+.8)+.009*np.sin(7*phi)+.0045*np.sin(13*phi+1.2)
          if kind=='lemon' else .016*np.sin(3*phi+.8)+.0065*np.sin(2*phi+1.2))
    if kind=='lemon':
        def turn_at(k):
            return np.arctan2(np.sin(phi-k),np.cos(phi-k))
        wave+=.125*np.exp(-.5*(turn_at(2.94)/.131)**2)+.038*np.exp(-.5*(turn_at(3.02)/.31)**2)
        wave+=.045*np.exp(-.5*(turn_at(-.07)/.23)**2)
        wave-=.031*np.exp(-.5*(turn_at(2.64)/.16)**2)
    rr=rho/(1+wave)
    mask=1-smooth(.982,1.005,rr)
    if contour_only:
        return mask
    z=np.sqrt(np.clip(1-rr**2,0,1))
    # One shared upper-left light. A reflected halftone keeps dark surfaces from looking cut out.
    diffuse=np.clip(-.55*u-.54*vv+.64*z,0,1)
    lift=np.clip(.39*u+.29*vv+.25*z,0,1)
    # Rounding requires a shape shadow and a quieter reflected light under it.
    terminator=1-smooth(.09,.47,diffuse)
    bounced=lift*ga(x+.15*rx,y+.69*ry,.66*rx,.19*ry)
    shade_strength={'apple':.092,'pear':.092,'lemon':.105}[kind]
    intensity=.43+.53*diffuse+.082*lift-shade_strength*terminator+.102*bounced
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
        stain((147,156,56),.81,x-91,y+6,25,22)
        stain((167,172,51),.52,x+98,y-12,31,20)
        stain((255,223,56),.98,x-18,y-25,57,38)
        stain((237,197,47),.82,x+24,y+11,63,37)
        stain((173,122,37),.68,x+39,y+44,46,29)
    # Smaller diffuse highlights in the matte fruit; never the same white dot everywhere.
    colors=local*intensity[...,None]
    colormod=v((7,3,-4))*diffuse[...,None]+v((-4,1,7))*(1-diffuse)[...,None]
    colors+=colormod
    # Colour the reflected light separately, not as a white perimeter.
    colors+=bounced[...,None]*v((6,3,-2))
    colors+=(2.3*broad+1.6*grain+1.6*mottled)[...,None]
    if kind=='lemon':
        citrus_rng=np.random.default_rng(12871)
        def citrus_field(sy,sx):
            p=gaussian_filter(citrus_rng.normal(size=(H,W)),(sy,sx))
            return p/(p.std()+1e-8)
        # Near-even spacing on the curved surface (not a flat pixel grid).
        # Fibonacci samples on a hemisphere keep a regular nearest-neighbour
        # spacing while the projected centres naturally pack at the rim.
        bumps=.55*citrus_field(1.42,1.66)+.27*citrus_field(2.48,2.77)
        groups=np.clip(.92+.11*citrus_field(5,6),.61,1.24)
        count=1120
        golden=np.pi*(3-np.sqrt(5))
        pitch=float(os.environ.get("BODEGON_LIMON_PORO","1.21"))
        pore=np.zeros((H,W),dtype=float)
        glint=np.zeros_like(pore)
        hollow=np.zeros_like(pore)
        for k in range(count):
            face=(k+.5)/count
            r0=np.sqrt(1-face*face)
            az=k*golden+.44
            uu=r0*np.cos(az);vv0=r0*np.sin(az)
            rr_stretch=1+.016*np.sin(3*az+.5)
            uu*=((.99-.12*abs(vv0)**1.5)*rr_stretch)
            cv=.99+.075*np.exp(-((uu+.30)/.54)**2)-.112*smooth(.28,.99,uu)
            vv0=vv0*cv+.035*uu
            px=x+rx*uu*np.cos(theta)-ry*vv0*np.sin(theta)
            py=y+rx*uu*np.sin(theta)+ry*vv0*np.cos(theta)
            xx,yy=int(round(px)),int(round(py))
            if rr[yy,xx]>.997: continue
            gr=float(citrus_rng.uniform(.87,1.13))*pitch
            rw=1.74*gr
            rh=(.60+.40*face)*1.60*gr
            sl=(slice(yy-5,yy+6),slice(xx-5,xx+6))
            dx=X[sl]-px;dy=Y[sl]-py
            alpha=np.arctan2(vv0,uu)
            ju=dx*np.cos(alpha)+dy*np.sin(alpha)
            jv=dy*np.cos(alpha)-dx*np.sin(alpha)
            nr=np.hypot(ju/rh,jv/rw)
            q=np.arctan2(jv,ju)
            nr=nr/(1+.095*np.cos(q*3+.07*k)+.062*np.sin(2*q+k))
            shade=np.clip(.49+.34*diffuse[yy,xx],.46,.86)
            pit=np.exp(-.5*(nr/.39)**2)
            ridge=np.exp(-.5*((nr-1.0)/.265)**2)
            angle_light=(.65*dx+.76*dy)/np.maximum(.45,np.hypot(dx,dy))
            pore[sl]=np.maximum(pore[sl],(pit*.86+.15*ridge)*shade)
            glint[sl]=np.maximum(glint[sl],ridge*np.clip(angle_light,0,1)*shade)
            hollow[sl]=np.maximum(hollow[sl],ridge*np.clip(-angle_light,0,1)*shade)
        coverage=smooth(1.001,.976,rr)
        gy,gx=np.gradient(gaussian_filter(bumps,.54))
        rind=np.clip((.56*gx+.69*gy)*25,-15,17)*groups
        rind*=(.28+.72*smooth(.16,.66,diffuse))*coverage
        # Restore the gentle dimple contrast; keep distribution and sizes.
        pit_strength=float(os.environ.get("BODEGON_HOYUELO_OSCURO","1.24"))
        colors+=(rind+(16.7*glint-11.2*hollow-21.4*pit_strength*pore)*coverage)[...,None]*v((1,.91,.53))
        # Attach at the upper shoulder, not at the widest lateral point.
        pp_y,pp_x=np.where(mask>.82)
        ax,ay=lemon_attachment(mask)
        inward=-.47*(X-ax)+.883*(Y-ay)
        across=.883*(X-ax)+.47*(Y-ay)
        step=smooth(2,7,inward)*(1-smooth(24,44,inward))*smooth(.91,.995,mask)
        for turn,curve,half,band_color,strength in [
         (-.37,-.0012,1.93,(126,115,40),.61),(-.21,-.0014,1.40,(222,197,72),.58),
         (.018,.0008,1.16,(116,100,37),.57),(.15,.0018,1.85,(210,167,61),.65),
         (.40,.0016,1.53,(139,117,43),.48),
        ]:
            delta=across-turn*inward-curve*inward*inward
            colors=veil(colors,band_color,strength*step*np.exp(-.5*(delta/half)**2))
        # Distinguish the opposite, blossom end from the stalk attachment.
        near_x=pp_x.min()
        bx=float(near_x+6)
        by=float(np.median(pp_y[pp_x<=near_x+3]))
        inside=smooth(.56,.99,mask)
        colors=veil(colors,(124,144,51),.64*ga(bx+1,by,12,8)*inside)
        colors=veil(colors,(83,99,36),.71*ga(bx,by+.7,2.5,2.2)*inside)
        colors=veil(colors,(190,186,77),.57*ga(bx-.7,by-1.6,2.6,.95)*inside)
        # Wax is visible as a wide low-saturation highlight with interruptions
        # from local pores. No pure whites, no sharp mirrored shape.
        sat=ga(x-.37*rx,y-.46*ry,.32*rx,.23*ry)*smooth(.39,.91,diffuse)
        sat*=np.clip(.85+.10*bumps-.54*pore,.32,1.05)
        core=ga(x-.34*rx,y-.49*ry,.18*rx,.11*ry)*smooth(.59,.96,diffuse)
        colors=veil(colors,(246,224,153),.38*sat)
        colors=veil(colors,(250,235,177),.25*core*np.clip(.9-.65*pore+.06*bumps,.37,1))
        satin_peak=ga(x-.39*rx,y-.46*ry,.095*rx,.089*ry)*smooth(.58,.93,diffuse)
        colors=veil(colors,(251,238,183),.29*satin_peak*np.clip(.83-.49*pore+.04*bumps,.52,1))
    else:
        shine=ga(x-.37*rx,y-.35*ry,.22*rx,.19*ry)*diffuse
        hot=ga(x-.39*rx,y-.43*ry,.087*rx,.064*ry)*diffuse
        colors=veil(colors,(234,207,148),shine*.28)
        colors=veil(colors,(255,239,197),hot*(.52 if kind=='apple' else .28))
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
        tx=x+10
        ty=y-.810*ry
        dx=X-tx
        # Foreshortened interior ellipse; shadow strengthens toward the stem.
        # This never displaces the mask, and fades before the silhouette.
        # Wide, recessed shoulder and separate dark root. Tilt the oval with
        # the viewed plane, and keep the near lip brighter than the deep wall.
        # Foreshortened asymmetric cross-section. The far wall is steep and
        # short; the near lip spreads out to the viewer. Keep distinct hue
        # families in each plane instead of tinting a symmetric oval.
        hx=dx+1.6
        hy=Y-(ty+4.4+.047*hx-.00155*hx*hx)
        inset=smooth(.91,.995,mask)*(1-smooth(.957,.994,rr))
        cavity_strength=float(os.environ.get("BODEGON_CAVIDAD","1.0"))
        def plane(points,blur):
            m=Image.new("L",(W,H)); d=ImageDraw.Draw(m)
            d.polygon([(tx+px,ty+py) for px,py in points],fill=255)
            return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)))/255*inset
        interrupted=np.clip(.76+.18*broad+.13*mottled,.35,1.10)
        # Shared upper-left illumination: darker upper-right inner wall,
        # ochre-yellow inner wall on the left, broken warm lower rim.
        # The outer yellow is intrinsic skin colour over a broad shoulder.
        # Asymmetric falloff goes farther down on the left and fades to a
        # quieter yellow-green on the right, with no uniform boundary.
        radius=float(os.environ.get("BODEGON_AMARILLO","1.85"))
        taper=ty+8+.14*dx-.0011*dx*dx
        dy=Y-taper
        xs=dx+5
        halo=np.hypot(xs/(62*radius),dy/(np.where(dy>0,35,20)*radius))
        mix=(1-smooth(.22,1.34,halo+.059*broad+.045*cloud))*inset
        west=smooth(39,-38,dx)
        facing=smooth(.14,.66,diffuse)
        colors=veil(colors,(219,142,54),.24*mix*facing)
        colors=veil(colors,(238,180,69),(.21+.30*west)*mix*facing*interrupted)
        colors=veil(colors,(174,159,68),.22*(1-west)*mix*(.45+.55*facing))
        shoulder=plane([(-63,10),(-46,-7),(-27,-9),(-12,-12),(6,-12),(23,-7),(42,-4),
                        (54,9),(45,17),(31,25),(11,34),(-11,30),(-32,26),(-50,18)],9.4)
        colors=veil(colors,(225,158,57),.47*shoulder*interrupted)
        far=plane([(-38,-2),(-19,-8),(-4,-7),(12,-4),(29,-6),(38,0),(30,12),
                   (16,20),(4,16),(-9,18),(-21,16),(-31,11)],3.3)
        colors=veil(colors,(113,64,33),np.clip(.77*cavity_strength*far,0,.93))
        olive=plane([(10,-3),(22,-4),(36,0),(37,6),(26,16),(16,19),(10,13),(10,7)],2.9)
        colors=veil(colors,(148,135,58),.56*olive*interrupted)
        left=plane([(-45,3),(-35,-3),(-25,-3),(-18,1),(-22,8),(-13,15),(-4,16),(-2,20),
                    (-17,20),(-26,15),(-38,11)],2.6)
        colors=veil(colors,(235,174,51),np.clip(.78*cavity_strength*left*interrupted,0,.90))
        near=plane([(-33,13),(-21,14),(-12,19),(-3,19),(2,23),(14,20),(22,18),(33,11),
                    (38,13),(34,21),(23,25),(12,27),(-1,28),(-15,25),(-25,22)],2.4)
        colors=veil(colors,(248,193,78),np.clip(.73*cavity_strength*near*interrupted,0,.83))
        cold_return=plane([(12,21),(21,19),(32,14),(33,18),(26,22),(18,25)],2.5)
        colors=veil(colors,(191,162,94),.51*cold_return)
        socket=plane([(-14,1),(-8,-2),(0,-2),(10,2),(17,6),(13,12),(7,16),(-2,15),
                      (-8,13),(-15,10),(-13,6)],2.35)
        colors=veil(colors,(66,42,24),np.clip(.91*cavity_strength*socket,0,.97))
        # Foreground lip projects in front of the inserted stem. One short
        # edge is crisp, then goes soft / lost along the right falloff.
        lip_front=plane([(-28,15),(-20,11),(-13,10),(-8,8),(-4,7),(1,8),(5,7),(11,6),(15,8),
                         (19,10),(25,12),(30,14),(24,17),(12,18),(3,17),(-5,17),(-12,19),(-24,19)],1.35)
        lip_crease=plane([(-30,13),(-21,9),(-14,8),(-8,6),(-4,6),(1,7),(5,6),(10,4),
                          (15,5),(21,8),(25,11),(20,10),(13,8),(8,7),(-1,10),(-8,10),(-16,11),(-23,13)],.85)
        edge_gain=float(os.environ.get("BODEGON_LABIO","1.0"))
        colors=veil(colors,(91,50,27),np.clip(.63*edge_gain*lip_crease,0,.92))
        colors=veil(colors,(235,173,68),np.clip(.69*edge_gain*lip_front*interrupted,0,.91))
        edge_glint=plane([(-21,12),(-16,10),(-10,10),(-5,8),(-1,9),(-4,12),(-10,13),(-17,13)],.75)
        colors=veil(colors,(248,200,101),np.clip(.47*edge_gain*edge_glint*interrupted,0,.88))
        light_turn=plane([(-38,6),(-31,5),(-25,7),(-19,11),(-20,15),(-27,11),(-34,10)],1.45)
        colors=veil(colors,(232,161,56),np.clip(.72*edge_gain*light_turn,0,.90))
        # Unequal colour slopes. Measure distance across the near wall, not
        # radius from the stem. The lit side rolls down more gradually.
        span=float(os.environ.get("BODEGON_GRADIENTE","1.20"))
        lipline=PchipInterpolator([-43,-31,-18,-8,3,14,26,38],
                                  [10.5,13,16,19,23,22,17,11])(np.clip(dx,-43,38))
        dist=lipline-(Y-ty)
        lit=smooth(29,-33,dx)
        run=span*(5.9+10.7*lit)
        t=np.clip(dist/run,0,1.30)
        settle=smooth(-4,2,dist)*(1-smooth(.86,1.28,t))
        widthfade=smooth(41,25,np.abs(dx+2))*inset
        gold=np.clip(1-t,0,1)**1.37
        body=smooth(.08,.47,t)*(1-smooth(.65,1.16,t))
        deep=smooth(.58,1.03,t)
        colors=veil(colors,(232,164,63),(.15+.40*lit)*gold*settle*widthfade)
        colors=veil(colors,(166,113,49),(.35+.36*lit)*body*settle*widthfade)
        colors=veil(colors,(151,147,70),(.6-.42*lit)*body*settle*widthfade)
        colors=veil(colors,(80,44,26),.64*deep*settle*widthfade)
        neckfade=plane([(-33,4),(-23,0),(-14,1),(-7,4),(-5,8),(-11,12),(-18,10),(-27,10)],2.8)
        colors=veil(colors,(157,101,47),.48*neckfade)
        cavity=np.maximum(.78*far,socket)
        # Short tapered skin streaks on the near slope, not spokes on a flat
        # disk. Their bends lean independently and their roots disappear.
        stripe_amount=float(os.environ.get("BODEGON_MANZANA_VETAS","0.73"))
        for spread,turn,length,start,apex,tone,dark in [
            (-73,-14,49,.20,.64,(197,118,62),.44),
            (-53, 12,44,.12,.58,(238,165,83),.54),
            (-31,-11,52,.24,.63,(157,76,45),.51),
            (-11,  8,37,.15,.54,(215,131,69),.51),
            ( 18,-10,42,.14,.56,(223,145,72),.48),
            ( 40, 13,52,.22,.59,(154,102,49),.57),
            ( 63, 10,41,.19,.56,(183,145,67),.49),
        ]:
            q=np.clip((hy+2.3)/length,0,1.3)
            center=spread*(.17+.83*q)+turn*q*(1-q)
            thickness=(.65+1.86*q+.16*broad)
            delta=hx-center
            path=np.exp(-.5*(delta/thickness)**2)
            band=smooth(start,start+.15,q)*(1-smooth(apex,.99,q))
            path*=band*smooth(.06,.68,1-cavity)*inset
            colors=veil(colors,tone,np.clip(stripe_amount*dark*path*(.83+.14*np.tanh(cloud)),0,.74))
        throat=np.exp(-.5*((dx/9.3)**2+((Y-ty-.75)/3.3)**2))*inset
        colors=veil(colors,(48,35,23),.68*throat)
    marks=Image.new("L",(W,H)); pen=ImageDraw.Draw(marks)
    if control_u is not None:
        # Keep the original stroke sampling schedule. A changed neck must not
        # randomly redistribute the lemon's texture or the global paper wash.
        phase0=np.arctan2(control_v,control_u)
        wave0=.016*np.sin(3*phase0+.8)+.0065*np.sin(2*phase0+1.2)
        r0=np.hypot(control_u,control_v)/(1+wave0)
        sample_mask=1-smooth(.982,1.005,r0)
        sample_diffuse=np.clip(-.55*control_u-.54*control_v+.64*np.sqrt(np.clip(1-r0**2,0,1)),0,1)
    else:
        sample_mask,sample_diffuse=mask,diffuse
    for i in range(830 if kind!='lemon' else 540):
        xx=rng.integers(x-rx-12,x+rx+12); yy=rng.integers(y-ry-12,y+ry+12)
        if sample_mask[yy,xx] < .90 or sample_diffuse[yy,xx] > .89: continue
        if kind=='lemon':
            k=rng.choice([1,1,1,2]); pen.ellipse((xx,yy,xx+k,yy+1),fill=int(rng.integers(10,36)))
        else:
            q=int(rng.integers(2,7)); direction=(xx-x)/rx
            pen.line((xx,yy,xx+direction*q*.63-.36*q,yy+q),fill=int(rng.integers(8,33)),width=1)
    colors=veil(colors,(84,66,34),np.asarray(marks.filter(ImageFilter.GaussianBlur(.38)))/255)
    c=c*(1-mask[...,None])+colors*mask[...,None]
    if kind in ('apple','pear'):
        # Short irregular stem with one fine lit plane; different lean per fruit.
        tx,ty=(x+10,y-ry*.810) if kind=='apple' else (x+int(np.tan(theta)*ry),y-ry*.99)
        stem=Image.new("RGBA",(W,H));d=ImageDraw.Draw(stem)
        tips=[(tx+3,ty+3),(tx-1,ty-4),(tx+3,ty-18),(tx+6,ty-28),(tx+2,ty-29),(tx-4,ty-17),(tx-6,ty-5),(tx-3,ty+4)]
        lift_stem=5 if kind=='apple' else 0
        if lift_stem:
            tips=[(sx,sy-lift_stem*np.clip((ty-sy)/22,0,1)+13*smooth(-10,3,sy-ty)) for sx,sy in tips]
        d.polygon(tips,fill=(81,58,40,239))
        d.line([(tx-4,ty-4),(tx-2,ty-15-.67*lift_stem),(tx+3,ty-27-lift_stem)],fill=(175,133,77,184),width=2)
        s=np.asarray(stem.filter(ImageFilter.GaussianBlur(.62)));alpha=s[...,3:]/255
        if kind=='apple':
            # Clip only the stem points behind the lower lip, rather than
            # painting a lighter line through a stem that sits on top.
            effective_y=Y-ty-(8.4+.12*(X-tx)+.027*(X-tx)**2)
            alpha=alpha*(1-smooth(-.9,1.3,effective_y))[...,None]
            s=s.copy()
            atten=smooth(-4,8,Y-ty)
            s[:,:,:3]=np.uint8(np.round(s[:,:,:3]*(1-.29*atten[...,None])))
        c=c*(1-alpha)+s[...,:3]*alpha
    return c
FRUIT=[('apple',524,449,109,120,-3,(215,84,48)),
       ('pear',383,521,103,135,13,(184,166,68)),
       ('lemon',697,538,124,97,-9,(229,187,57))]
def dish(c):
    # A shallow hammered pewter platter viewed in perspective.
    u=(X-535)/307
    v0=(Y-609-.033*(X-535))/82
    def shape(vv):
        angle=np.arctan2(vv,u)
        def dent(center,width):
            angle_delta=np.arctan2(np.sin(angle-center),np.cos(angle-center))
            return np.exp(-.5*(angle_delta/width)**2)
        rim_shape=1+.0068*np.sin(3*angle+.48)+.0039*np.cos(5*angle)
        rim_shape-=.017*dent(1.86,.10)+.012*dent(2.84,.068)+.009*dent(.56,.061)
        rim_shape+=.009*dent(2.13,.14)
        radius=np.hypot(u,vv)/rim_shape
        return radius
    r=shape(v0); rb=shape(v0-.095)
    mask=1-smooth(.989,1.006,r); wall=1-smooth(.989,1.005,rb)
    # A narrow contact beneath the front body and a broader offset shadow.
    overlap=np.exp(-.5*(((X-569)/247)**2+((Y-655-.043*(X-535))/26)**2))
    y_near=609+.033*(X-535)+82*np.sqrt(np.maximum(0,1-u*u))
    contact_below=Y-y_near-7.5
    contact_width=np.exp(-.5*((u-.04)/.65)**2)*(np.abs(u)<.98)
    crescent=contact_width*np.exp(-.5*((contact_below-2.1)/5.5)**2)
    penumbra=contact_width*np.exp(-.5*((contact_below-7.4)/10.5)**2)
    c=veil(c,(36,27,24),.48*overlap*(1-.45*mask)+.35*crescent+.21*penumbra)
    # Matte pewter: reflected values follow the changing surface normal.
    # No wood field or longitudinal marks; only small isotropic patina.
    matte_rng=np.random.default_rng(14063)
    matte=gaussian_filter(matte_rng.normal(size=(H,W)),1.9)
    matte=np.clip(matte/(matte.std()+1e-8),-2.8,2.8)
    direction=np.arctan2(v0,u)
    def arc(center,spread):
        angle=np.arctan2(np.sin(direction-center),np.cos(direction-center))
        return np.exp(-.5*(angle/spread)**2)
    near=smooth(-.30,.64,v0)
    # Block large, dissimilar value masses before any surface marks.
    side=v((35,32,28))+np.zeros_like(c)
    side+=(21*arc(2.45,.42)+5*arc(.18,.48)+1.2*matte)[...,None]
    c=c*(1-wall[...,None])+side*wall[...,None]
    mode=float(os.environ.get("BODEGON_PLANO_METAL","1.15"))
    metal=v((59,57,51))+np.zeros_like(c)
    def soft_patch(cx,cy,sx,sy,slope):
        dx=X-cx
        return np.exp(-.5*((dx/sx)**2+((Y-cy-slope*dx)/sy)**2))
    amber=soft_patch(337,601,102,25,-.11)*(1-smooth(.94,1.005,r))
    dull=soft_patch(529,615,114,34,.10)
    lift=soft_patch(578,648,82,14,-.095)
    cool=soft_patch(779,618,72,27,-.23)
    metal+=mode*(amber[...,None]*v((49,31,9))-dull[...,None]*v((20,20,19))+
                 lift[...,None]*v((13,16,12))+cool[...,None]*v((4,14,17)))
    # An uneven wash, stronger in the warmer field, weaker on the cool plane.
    wide=gaussian_filter(matte_rng.normal(size=(H,W)),(4.4,8.7))
    wide=np.clip(wide/(wide.std()+1e-8),-2.7,2.7)
    metal+=((2+3.1*amber+1.4*cool)*wide+1.65*matte+.42*grain)[...,None]
    inner=np.exp(-.5*((r-.755)/.081)**2)
    metal=veil(metal,(31,32,28),inner*(.17+.54*arc(1.46,.65)+.39*arc(.26,.41)))
    flank=smooth(.793,.862,r)*(1-smooth(.994,1.007,r))
    metal=veil(metal,(83,69,49),flank*(.22+.60*arc(2.8,.53)))
    metal=veil(metal,(38,40,37),.68*flank*arc(1.29,.70))
    metal=veil(metal,(91,101,93),.50*flank*arc(.38,.31))
    # Layered light on the shallow curve: broad dim band, separate small
    # streak and lip falloff. The rim does not carry one continuous highlight.
    roll=.931+.007*np.cos(direction+.6)+.012*arc(1.85,.115)-.011*arc(2.81,.10)
    roll2=.845-.019*arc(.56,.29)+.010*np.sin(3*direction)
    def band(px,spread):
        return np.exp(-.5*((r-px)/spread)**2)
    breakup=np.clip(.74+.14*wide+.10*matte,.35,1)
    metal=veil(metal,(148,137,111),band(roll,.022)*(.68*arc(2.35,.46)+.34*arc(1.31,.29))*breakup)
    metal=veil(metal,(154,154,136),band(roll2,.024)*.85*arc(.52,.39)*breakup)
    metal=veil(metal,(193,183,148),band(roll+.017,.008)*(.85*arc(2.52,.27)+.52*arc(1.52,.13))*breakup)
    metal=veil(metal,(185,184,158),band(roll+.009,.010)*.67*arc(.39,.21)*breakup)
    # Blurred, colour-bearing reflections of nearby fruit. Neither wood
    # grain nor the silhouette is mirrored. Each streak has a broader halo.
    amount=0 if SOLO_ENTORNO else float(os.environ.get("BODEGON_REFLEJOS","1.48"))
    for xe,ye,w,h,flow,tilt,colors,gain in [
        (363,650,38,12,-.68,.17,((158,150,64),(94,114,55)),.71),
        (522,566,33,23,.49,-.13,((176,96,55),(125,62,47)),.68),
        (685,635,39,14,-.38,-.16,((204,169,66),(139,117,43)),.78),
    ]:
        d=Y-ye
        expansion=1+.016*np.maximum(d,0)
        x=X-xe-flow*d
        along=d-tilt*x
        core=np.exp(-.5*((x/(w*expansion))**2+((along-8)/(h*.68))**2))
        bloom=np.exp(-.5*((x/(w*1.6*expansion))**2+((along-15)/(h*1.2))**2))
        taper=(1-smooth(.83,.976,r))*smooth(-17,5,d)
        broken=np.clip(.92+.045*wide,.77,1.05)
        metal=veil(metal,colors[1],np.clip(amount*gain*.39*bloom*taper,0,.81))
        metal=veil(metal,colors[0],np.clip(amount*gain*.69*core*taper*broken,0,.91))
    # Old handling leaves small groups of scratches, softened tarnish and
    # a scuff across a bent area of the lip. Marks have direction and scale.
    stains=ga(631,660,46,10)*np.clip(.57+.17*matte,0,1)+.63*ga(311,642,27,11)
    metal=veil(metal,(71,58,43),.34*stains)
    metal=veil(metal,(40,42,38),.32*arc(1.88,.18)*np.exp(-.5*((r-.972)/.026)**2)*np.clip(.65+.25*matte,0,1))
    metal=veil(metal,(146,140,121),.28*arc(2.03,.12)*np.exp(-.5*((r-.956)/.010)**2)*np.clip(.57+.34*matte,0,1))
    marks=Image.new("L",(W,H)); md=ImageDraw.Draw(marks)
    for x,y,length,rise,val in [(454,663,15,-2,92),(462,667,11,-1,125),(461,670,8,-2,82),
       (594,673,19,1,112),(609,671,9,0,88),(617,673,14,-1,107),(744,640,8,-2,91),
       (717,652,10,-3,75),(328,644,8,2,114),(334,643,13,3,102)]:
        md.line((x,y,x+length,y+rise),fill=val,width=1)
    wear=np.asarray(marks.filter(ImageFilter.GaussianBlur(.38)))/255
    metal=veil(metal,(174,162,136),.69*wear)
    c=c*(1-mask[...,None])+metal*mask[...,None]
    return c, mask

def supporting_shadow(c, anchor_x, anchor_y, half_width, contact_width, receiver):
    # A thin contact at the real foot, falling off quickly; a wider cast shadow
    # only in the shared light direction, with penumbra increasing away from contact.
    y0=anchor_y+.85
    for ox,oy,a in [(13,3,.25),(39,7,.21),(62,14,.12)]:
        dx=X-(anchor_x+ox)
        dy=Y-y0-oy-.09*dx
        ext=np.exp(-.5*((dx/(half_width*.73+ox*.42))**2+(dy/(2.2+ox*.17))**2))
        c=veil(c,(41,34,32),a*ext*receiver)
    near=ga(anchor_x+3,y0+1.6,contact_width,4.0)
    core=ga(anchor_x+.3,y0,contact_width*.62,1.7)
    attach=ga(anchor_x+5,y0+3.3,contact_width*1.35,5.6)
    return veil(c,(32,26,24),(.48*near+.43*core+.28*attach)*receiver)
def lemon_attachment(mask):
    yy,xx=np.where(mask>.82)
    ax=int(xx.max()-36)
    ys=yy[xx==ax]
    return float(ax),float(ys.min()+6.6)

def lemon_sprig(c, ax,ay):
    # The leaves grow from petioles on a short twig, not directly from rind.
    light_seed=np.random.default_rng(128711)
    c=veil(c,(95,91,36),.26*ga(ax-4,ay+4,10,5.3))
    c=veil(c,(160,149,67),.39*ga(ax-1,ay+2,5.4,4.6))
    c=veil(c,(85,79,35),.52*ga(ax+.7,ay+.2,3.,2.7))
    # Work in a small oversampled patch so the short stem and pale torn end
    # read as material, rather than a hard isolated dot.
    sx,sy=int(ax)-94,int(ay)-122
    w,h=222,157
    out=Image.new("RGBA",(w*3,h*3))
    d=ImageDraw.Draw(out)
    def xy(pt):
        rot=-.45
        a,b=pt
        px=np.cos(rot)*a-np.sin(rot)*b
        py=np.sin(rot)*a+np.cos(rot)*b
        return ((px+ax-sx)*3,(py+ay-sy)*3)
    def line(pts,co,width):
        d.line([xy(p) for p in pts],fill=co,width=round(width*3),joint="curve")
    def poly(pts,co):
        d.polygon([xy(p) for p in pts],fill=co)
    line([(-1.5,2.1),(3,-1),(7,-5),(13,-9),(23,-13)],(75,70,32,255),4.4)
    line([(.8,0),(6,-5.1),(13,-9.6),(22,-14)],(135,135,68,228),1.25)
    line([(7.2,-4.7),(1,-13),(-4,-21)],(76,99,36,250),2.1)
    line([(17,-10),(24,-6),(32,-4)],(77,99,39,241),2.0)
    def leaf(start,tip,width,bend,hue,phase):
        # Elliptic citrus blade, changing cross-section along a curved
        # midrib. Render gradual values across the blade, not two halves.
        a,b=np.array(xy(start))/3.,np.array(xy(tip))/3.
        direction=(b-a)/np.linalg.norm(b-a)
        n=np.array([-direction[1],direction[0]])
        yy,xx=np.mgrid[:h*3,:w*3]/3.
        vx=xx-a[0]; vy=yy-a[1]
        t=np.clip((vx*direction[0]+vy*direction[1])/np.linalg.norm(b-a),0,1)
        bend_curve=bend*np.sin(np.pi*t)*(.75+.25*t)
        p0=(vx*n[0]+vy*n[1])-bend_curve
        edge_roll=1+.044*np.sin(29*t+phase)+.022*np.sin(49*t+.7)
        thick=width*np.sin(np.pi*t)**.93*edge_roll
        thick*=np.where(p0<0,1.04-.23*t,.86+.13*t)
        u=p0/(thick+.15)
        envelope=(1-smooth(.975,1.01,np.abs(u)))*smooth(.005,.031,t)*(1-smooth(.984,.999,t))
        hue0=np.array(hue)[None,None,:].astype(float)
        # Vein side facing the upper-left light lifts, then rolls into shadow.
        blade_light=(12*np.exp(-.5*((u+.30)/.44)**2)-11*smooth(.0,.93,u)
                     -9*smooth(.62,.98,np.abs(u))+7*np.sin(np.pi*t))
        sub=gaussian_filter(light_seed.normal(size=(h*3,w*3)),(3.1,4.2))
        sub/=sub.std()+1.e-8
        veins=np.exp(-((np.sin(np.pi*(14*t-1.6*np.abs(u)+.14*np.sin(9*t))))/.34)**2)
        veins*=smooth(.09,.28,np.abs(u))*(1-smooth(.69,.94,np.abs(u)))
        light=hue0+(blade_light+3.1*sub+4.4*veins)[...,None]*[1,.98,.69]
        mid=np.exp(-.5*(p0/.46)**2)*smooth(.01,.12,t)*(1-smooth(.73,.97,t))
        light+=mid[...,None]*[30,27,13]
        overlay=np.uint8(np.clip(np.dstack((light,255*envelope)),0,255))
        out.alpha_composite(Image.fromarray(overlay))
    leaf((-4,-21),(-39,-74),14.7,-5.7,(63,85,34),.75)
    leaf((32,-4),(104,7),16.7,7.1,(66,91,36),1.37)
    # Tiny pale cut face at the end of the short fork, not on the fruit skin.
    poly([(21.8,-11.5),(22.5,-15.0),(24.5,-15.5),(26.0,-13.6),(24.2,-11.6)],(212,202,153,242))
    line([(22.0,-12.1),(24.4,-12.2)],(97,83,42,197),.66)
    local=np.asarray(out.resize((w,h),Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(.52)),dtype=float).copy()
    ly,lx=np.mgrid[:h,:w]
    tinted=(local[...,1]>local[...,0]+5)&(local[...,3]>30)
    wash=gaussian_filter(light_seed.normal(size=(h,w)),(1.45,3.8))
    wash=wash/(wash.std()+1.e-6)
    value=5.1*wash-8*(lx/w)-3*np.cos(ly/8)
    local[...,:3]+=tinted[...,None]*value[...,None]*[1,.93,.62]
    a=local[...,3:]/255
    c[sy:sy+h,sx:sx+w]=c[sy:sy+h,sx:sx+w]*(1-a)+local[...,:3]*a
    return c

bg,receiver=dish(bg)
if not SOLO_ENTORNO:
    for spec in FRUIT:
        shape=fruit(None,*spec,contour_only=True)
        py,px=np.where(shape>.8)
        y_floor=int(py.max())
        small=px[py>=y_floor-2]
        x_floor=float(np.median(small))
        cw=max(8,min(24,np.ptp(small)*.61))
        print(f"{spec[0]} · contacto ({x_floor:.1f}, {y_floor}) ancho {cw:.1f}")
        assert receiver[y_floor,int(x_floor)]>.99
        bg=supporting_shadow(bg,x_floor,y_floor,spec[3],cw,receiver)
    for spec in FRUIT:
        bg=fruit(bg,*spec)
    rind=fruit(None,*FRUIT[-1],contour_only=True)
    sprig_x,sprig_y=lemon_attachment(rind)
    bg=lemon_sprig(bg,sprig_x,sprig_y)
# Tinted paper tooth and wash modulation shared by all planes, without using reference files.
# Keep the existing paper wash independent of how many fruit marks are sampled.
wash_rng=np.random.default_rng()
wash_rng.bit_generator.state={'bit_generator': 'PCG64', 'state': {'state': 19958137277067964178437684374271131865, 'inc': 128054109980556951329394125560110828017}, 'has_uint32': 0, 'uinteger': 2074626994}
wash_field=gaussian_filter(wash_rng.normal(size=(H,W)),(2.2,3.8))
wash_field/=wash_field.std()+1.e-8
pigment=(.83*grain+.51*wash_field)*np.clip((233-bg.mean(axis=2))/94,.28,1.3)
bg+=pigment[...,None]
im=Image.fromarray(np.uint8(np.clip(bg,0,255)))
im=im.crop((86,145,1014,830))
im.save(sys.argv[1] if len(sys.argv)>1 else 'BODEGON_ESTUDIO.jpg',quality=94,optimize=True)
