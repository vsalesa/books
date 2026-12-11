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
def top_fold(p0,slope,curve,y0,width,length,amplitude,offset):
    v=Y-y0; t=X-(p0+slope*v+curve*v*v)
    env=np.exp(-.5*((v/length)**2))
    return amplitude*env*(np.exp(-.5*(t/width)**2)-.90*np.exp(-.5*((t-offset)/(width*.62))**2))
top_tone=(top_fold(371,-.42,.0004,700,23,48,30,22)
          +top_fold(548,-.81,.0011,724,25,74,25,23)
          +top_fold(661,.40,-.0017,735,18,53,28,21))
# Oblique crest rises from under the platter. Its near slope is broader than
# the far face; the valley breaks before reaching the other folds.
second_y=Y-(691+.34*(X-414)+.0018*(X-414)**2)
across=ga(415,722,116,55)*smooth(2,32,edge)
top_tone+=across*(28*np.exp(-.5*((second_y+8)/8.6)**2)
                  -48*np.exp(-.5*((second_y-4.1)/9.3)**2))
fork=Y-(731-.28*(X-510)-.0024*(X-510)**2)
top_tone+=ga(481,740,52,36)*smooth(4,17,edge)*(17*np.exp(-.5*((fork+4)/3.2)**2)
                                               -29*np.exp(-.5*((fork-5)/6.7)**2))
fall=depth_front
turned=smooth(-7,10,fall)
u1=X-(377+.51*fall-.0018*fall*fall)
u2=X-(618-.42*fall+.0017*fall*fall)
left_valley=np.exp(-.5*(u1/np.where(u1<0,8.5,26.5))**2)*smooth(-6,13,fall)
right_valley=np.exp(-.5*(u2/np.where(u2<0,22.,8.5))**2)*smooth(-1,23,fall)
u3=X-(502-.21*fall+.0026*fall*fall)
centre_ridge=np.exp(-.5*(u3/np.where(u3<0,32.,15.))**2)*smooth(8,41,fall)
drape_tone=(-31+34*ga(322,793,39,106)-54*left_valley
           +30*ga(487,786,68,93)+16*centre_ridge-50*right_valley+12*ga(675,801,33,86))
drape_tone-=15*ga(619,773,24,16)*smooth(0,7,fall)
fold=1.30*top_tone*(1-turned)+1.08*drape_tone*turned
crease=21*np.exp(-.5*((fall+1.6)/3.8)**2)-22*np.exp(-.5*((fall-8)/5.8)**2)
# The lit line breaks where the folds turn. A continuous roll would look molded.
fall_breaks=(1-.81*ga(390,759,27,19))*(1-.79*ga(615,763,26,20))
crease*=smooth(7,28,edge)*fall_breaks
cloth_base+=(fold+crease+1.35*grain+1.9*linen_noise)[...,None]
# Cloth on the wood: short dark contact plus a softer shadow in the light direction.
cast=np.roll(gaussian_filter(C,5),(5,9),axis=(0,1))
cast[:7]=0; cast[:,:10]=0
contact=np.exp(-.5*((edge+1.7)/2.3)**2)*smooth(598,632,Y)*(edge<0)
bg=veil(bg,(65,49,38),(.39*cast*(1-C)+.25*contact)*(.88+.12*front))
# The hem follows the curves; paint a lost edge at the bottom, not a crisp outline.
hem=(smooth(2,4,edge)*(1-smooth(5.2,9,edge)))*smooth(612,653,Y)
u=X+fold*.63+1.14*linen_noise
w=Y+(1-turned)*fold*.38+turned*(.30*fold+4.3)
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
cloth_base+=weave[...,None]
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
        VV=V-.032*np.cos(5*U)
    u=U/width; vv=VV
    rho=np.hypot(u,vv);phi=np.arctan2(vv,u)
    wave=(.014*np.sin(3*phi+.8)+.009*np.sin(7*phi)+.0045*np.sin(13*phi+1.2)
          if kind=='lemon' else .016*np.sin(3*phi+.8)+.0065*np.sin(2*phi+1.2))
    if kind=='lemon':
        wave+=.08*np.exp(-((np.cos(phi)+1)/.095)**2)+.052*np.exp(-((np.cos(phi)-1)/.072)**2)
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
        stain((170,174,70),.82,x-68,y+3,25,26)
        stain((251,220,75),.94,x-19,y-27,45,30)
        stain((174,126,56),.48,x+49,y+32,36,22)
    # Smaller diffuse highlights in the matte fruit; never the same white dot everywhere.
    colors=local*intensity[...,None]
    colormod=v((7,3,-4))*diffuse[...,None]+v((-4,1,7))*(1-diffuse)[...,None]
    colors+=colormod
    # Colour the reflected light separately, not as a white perimeter.
    colors+=bounced[...,None]*v((6,3,-2))
    colors+=(2.3*broad+1.6*grain+1.6*mottled)[...,None]
    if kind=='lemon':
        # Small raised islands with a lit lip and a dark side, not black dots.
        citrus_rng=np.random.default_rng(12871)
        def citrus_field(sy,sx):
            p=gaussian_filter(citrus_rng.normal(size=(H,W)),(sy,sx))
            return p/(p.std()+1e-8)
        pits0=.72*citrus_field(1.42,1.66)+.45*citrus_field(2.48,2.77)
        pore_groups=np.clip(.75+.30*citrus_field(5,6),.2,1.36)
        relief=gaussian_filter(np.clip(pits0-.05,0,1.7),.38)
        gy,gx=np.gradient(relief)
        rind=np.clip((.56*gx+.69*gy)*63,-20,22)*pore_groups
        rind*=smooth(.16,.66,diffuse)*smooth(.94,.64,rr)
        shadow_pores=8.1*np.clip(citrus_field(.78,.93)-1.16,0,1.87)*pore_groups
        colors+=(rind-shadow_pores)[...,None]*v((1,.91,.49))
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
        tx=x+10
        ty=y-.810*ry
        dx=X-tx
        # Foreshortened interior ellipse; shadow strengthens toward the stem.
        # This never displaces the mask, and fades before the silhouette.
        # Wide, recessed shoulder and separate dark root. Tilt the oval with
        # the viewed plane, and keep the near lip brighter than the deep wall.
        width,depth,amount=64,26,.88
        hx=dx+1.6
        hy=Y-(ty+4.4+.047*hx-.00155*hx*hx)
        bowl=np.hypot(hx/width,hy/depth)
        inset=smooth(.91,.995,mask)*(1-smooth(.957,.994,rr))
        cavity=np.maximum(0,(1-smooth(.02,1.13,bowl)))*inset
        far=.76+.24*smooth(4.0,-8.0,hy)
        colors=veil(colors,(76,49,32),amount*cavity*far)
        throat=np.exp(-.5*((dx/9.3)**2+((Y-ty-.75)/3.3)**2))*inset
        colors=veil(colors,(48,35,23),.68*throat)
        near=np.exp(-.5*((hx/33)**2+((hy-18.0)/5.7)**2))*inset
        near*=smooth(15,-24,hx)*(.52+.48*(1-cavity))
        colors=veil(colors,(229,168,96),.30*near)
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
            tips=[(sx,sy-lift_stem*np.clip((ty-sy)/22,0,1)) for sx,sy in tips]
        d.polygon(tips,fill=(81,58,40,239))
        d.line([(tx-4,ty-4),(tx-2,ty-15-.67*lift_stem),(tx+3,ty-27-lift_stem)],fill=(175,133,77,184),width=2)
        s=np.asarray(stem.filter(ImageFilter.GaussianBlur(.62)));alpha=s[...,3:]/255
        c=c*(1-alpha)+s[...,:3]*alpha
    return c
FRUIT=[('apple',524,449,109,120,-3,(215,84,48)),
       ('pear',383,521,103,135,13,(184,166,68)),
       ('lemon',697,553,124,81,-9,(229,187,57))]
def dish(c):
    # A shallow hammered pewter platter viewed in perspective.
    u=(X-535)/307
    v0=(Y-609-.033*(X-535))/82
    def shape(vv):
        angle=np.arctan2(vv,u)
        radius=np.hypot(u,vv)/(1+.0041*np.sin(3*angle+.48)+.0035*np.cos(5*angle))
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
    # No longitudinal wood texture in the metal. Its sheen comes from the
    # shape and environment reflections, modulated by a separate matte patina.
    matte_rng=np.random.default_rng(14063)
    matte=gaussian_filter(matte_rng.normal(size=(H,W)),(3.3,4.7))
    matte=np.clip(matte/(matte.std()+1e-8),-2.8,2.8)
    direction=np.arctan2(v0,u)
    side=v((57,53,49))+np.zeros_like(c)
    side+=(36*np.exp(-.5*((u+.61)/.25)**2)+2.5*matte+.9*grain)[...,None]*.61
    c=c*(1-wall[...,None])+side*wall[...,None]
    metal=v((77,79,76))+np.zeros_like(c)
    warm=ga(556,598,147,29)
    cool=ga(710,637,162,28)
    metal+=warm[...,None]*v((18,10,1))+cool[...,None]*v((-13,-4,9))
    # Broad soft field from left, cooler reflected air on right. Direction
    # follows the shallow bowl; the small fruit reflections lose their shape.
    metal+=(30*np.exp(-.5*((u+.52)/.51)**2)-16*np.clip(v0+.22,0,1.3)+2.1*matte+.85*grain)[...,None]
    hollow=np.exp(-.5*((r-.758)/.086)**2)
    metal=veil(metal,(49,49,46),.57*hollow*(.95-.34*np.clip(-v0,0,1)))
    for px,py,wx,wy,col,strength in [
      (370,654,62,7.3,(120,110,62),.42),
      (537,573,72,8.3,(107,58,43),.31),
      (692,644,79,10.6,(151,119,51),.31)]:
        metal=veil(metal,col,strength*ga(px,py,wx,wy)*smooth(.83,.71,r))
    rim=(smooth(.794,.828,r)*(1-smooth(.974,1.009,r)))
    metal=veil(metal,(109,107,96),rim*(.73+.24*np.clip(-u,0,1)))
    near=np.clip(v0+.24,0,1)
    pat=np.clip(.76+.18*np.tanh(matte)+.10*grain,.16,1.15)
    def arc(center,spread):
        angle=np.arctan2(np.sin(direction-center),np.cos(direction-center))
        return np.exp(-.5*(angle/spread)**2)
    glints=.10+.72*arc(2.69,.33)+.45*arc(1.82,.29)+.23*arc(.42,.21)
    # A broken lit crest and a darker return; never an equal-width bright ring.
    rip=.952+.0027*np.sin(direction*5+.42)
    metal=veil(metal,(217,208,186),.88*np.exp(-.5*((r-rip)/(.007+.005*glints))**2)*glints*pat)
    metal=veil(metal,(52,50,45),.60*np.exp(-.5*((r-.870)/.025)**2)*near)
    metal=veil(metal,(164,152,126),.37*np.exp(-.5*((r-.916)/.017)**2)*near*(.12+.66*arc(2.0,.48))*pat)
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
# Tinted paper tooth and wash modulation shared by all planes, without using reference files.
pigment=(.83*grain+.51*grad_noise(2.2,3.8))*np.clip((233-bg.mean(axis=2))/94,.28,1.3)
bg+=pigment[...,None]
im=Image.fromarray(np.uint8(np.clip(bg,0,255)))
im=im.crop((86,145,1014,830))
im.save(sys.argv[1] if len(sys.argv)>1 else 'BODEGON_ESTUDIO.jpg',quality=94,optimize=True)
