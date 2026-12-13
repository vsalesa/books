"""Original still life. No source pixels; deterministic brush/material study."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
import sys, os
QUILL='--pluma' in sys.argv
if QUILL: sys.argv.remove('--pluma')
NO_INK_NEIGHBOR=os.getenv('ESTUDIO_SIN_TINTERO')=='1'
NO_BOOK_NEIGHBOR=os.getenv('ESTUDIO_SIN_LIBRO')=='1'
W,H=1100,820
Y,X=np.mgrid[:H,:W].astype('float32')
rng=np.random.default_rng(81462)
def noise(sy,sx):
    n=gaussian_filter(rng.normal(size=(H,W)).astype('float32'),(sy,sx))
    return np.clip(n/(n.std()+1e-8),-2.6,2.6)
f=noise(.64,.68); sm=noise(2.4,4.8); broad=noise(24,33); drag=noise(1.05,9); paper=noise(.42,.5)
def g(x,y,sx,sy):
    return np.exp(-.5*((X-x)**2/sx**2+(Y-y)**2/sy**2))
def mask(points):
    im=Image.new('L',(W*2,H*2)); ImageDraw.Draw(im).polygon([(round(x*2),round(y*2)) for x,y in points],fill=255)
    return np.asarray(im.resize((W,H),Image.Resampling.LANCZOS)).astype('float32')/255
def rounded(points,radii):
    # Round named corners only, with distinct radii; keep designed straight spans.
    pts=[np.asarray(z,float) for z in points]
    out=[]
    for i,(b,r) in enumerate(zip(pts,radii)):
        a=pts[i-1];c=pts[(i+1)%len(pts)]
        e=b+(a-b)*min(.40,r/max(1,np.linalg.norm(a-b)))
        f=b+(c-b)*min(.40,r/max(1,np.linalg.norm(c-b)))
        out.extend([(1-t)**2*e+2*t*(1-t)*b+t*t*f for t in np.linspace(0,1,7)])
    return out
def tame_edge(cx,cy,sx,sy,radius,amount):
    # Blend only a narrow band where one material curves between two planes.
    global C
    w=g(cx,cy,sx,sy)*amount
    old=C
    low=gaussian_filter(C,(radius,radius,0))
    C=old+(low-old)*w[...,None]
def ell(x,y,rx,ry):
    return mask([(x+rx*np.cos(t),y+ry*np.sin(t)) for t in np.linspace(0,2*np.pi,160)])
def rgb(c,v):
    return np.array(c)+v[...,None]*np.array([1.00,.91,.76])
def mix(m,c):
    global C
    C=C*(1-m[...,None])+c*m[...,None]
def shade(m,k):
    global C
    C*=1-k*m[...,None]
def mat(m,c,v): mix(m,rgb(c,v))
def pathseg(draw,p,fill,w=1):
    draw.line([(int(x),int(y)) for x,y in p],fill=tuple(fill),width=w,joint='curve')
def drawing(fn,blur=.25):
    a=Image.fromarray(np.uint8(np.clip(C,0,255))); d=ImageDraw.Draw(a);fn(d)
    return np.asarray(a.filter(ImageFilter.GaussianBlur(blur))).astype('float32')
def get(mode):
    a=np.uint8(np.clip(C+paper[...,None]*1.8,0,255))
    if mode=='value':
        a=np.uint8(a@np.array([.213,.715,.072]))
        return Image.fromarray(a,'L')
    return Image.fromarray(a)
# Tall vertical light from a high window on the right, no candle glow.
C=rgb((30,32,31),26*g(865,345,235,288)-11*g(70,50,445,280)+2.4*broad+1.4*sm+.8*f)
wall=Y>=552+1.4*np.sin(X/205)
wood=2.45*drag+2.3*sm+5.0*broad+2.4*np.sin(Y*.29+1.6*broad+.004*X)+1.2*f
wood-=6*g(436,708,340,2.8)*(0.66+.20*broad)
light=65*g(842,586,465,227)
mat(wall.astype(float),(50,39,34),light+wood-11*(Y-550)/260)
rim=Y>(752+1.7*np.sin(X/186))
mat(rim.astype(float),(40,32,29),.43*light+wood-.6*(Y-757))
mat(g(570,751,1500,.95)*.89,(134,95,67),.36*light+wood)
for j in range(31):
    cy=rng.uniform(564,749);cx=rng.uniform(40,1090);ln=rng.uniform(16,190)
    line=g(cx,cy,ln,.38+rng.uniform(0,.55))*(.33+.13*sm)
    shade(line,.19)
# Neutral blue gray cloth. Height and projected texture share fold phase.
clx=np.arange(0,528,2)
edge=PchipInterpolator([0,44,114,208,295,338,385,421,475,512,526],[746,729,717,701,688,685,694,717,735,754,779])(clx)
cloth=mask(list(zip(clx,edge))+[(527,795),(514,819),(0,819)])
# Three folds with different causes and extents; no global repeated wave.
crest1=PchipInterpolator([0,72,172,270,380,527],[790,779,759,739,720,733])(np.clip(X,0,527))
crest2=PchipInterpolator([0,130,220,319,405,527],[873,837,811,785,768,777])(np.clip(X,0,527))
crest3=PchipInterpolator([0,70,145,224,317,527],[768,758,740,723,715,729])(np.clip(X,0,527))
def foldshape(curve,left,right,width,lift,drop,reach):
    d=Y-curve
    taper=np.clip((X-left)/61,0,1)*np.clip((right-X)/reach,0,1)
    w=width*(.72+.28*g(315,757,127,245))
    return taper*(lift*np.exp(-.5*((d+.55*w)/w)**2)-drop*np.exp(-.5*((d-1.11*w)/(1.31*w))**2))
fold=foldshape(crest1,-90,503,9.3,25,26,125)+foldshape(crest2,121,572,14.4,32,28,108)+foldshape(crest3,9,335,5.1,10,9,112)
shade(gaussian_filter(cloth,6),.25)
near_edge=np.interp(X,clx,edge)
seat=(np.exp(-.5*((Y-near_edge)/2.65)**2)*
      (.45*g(288,710,118,55)+.45*g(467,756,40,44)))
shade(seat*(1-cloth),.48)
fabric=fold+12*g(440,729,295,139)
edge_roll=np.exp(-.5*((Y-near_edge-4.3)/2.1)**2)
fabric+=edge_roll*(8*g(336,697,54,23)+9*g(469,751,41,37)-7*g(172,727,66,34))
# Local bend of woven threads follows the dominant crease, not screen coordinates.
df=np.gradient(fold,axis=0)
wu=X+.15*fold+.47*np.sin(Y*.073)
wv=Y-.34*X+.61*fold
overlap=np.sin(wu*1.35)*np.sin(wv*1.62)
weave=(1.65*np.cos(wu*1.35)+1.55*np.cos(wv*1.62)+1.35*overlap)*(1-.32*np.clip(abs(df)/3.2,0,1))
weave*=.69+.19*np.clip(f*.72+1.15,0,1.9)
mat(cloth,(57,64,68),fabric+1.1*f+1.65*sm+weave)
def folds(d):
    # Interrupted interwoven filaments follow the lower turn instead of floating above it.
    for j in range(125):
        x=rng.uniform(5,444); y=rng.uniform(748,817)
        if cloth[int(y),int(x)]>.98:
            k=rng.uniform(-7,12)
            base=C[int(y),int(x)]+k
            pathseg(d,[(x,y),(x+1.4,y+rng.uniform(.25,1.3))],np.clip(base,0,255).astype(int))
C=drawing(folds)
# Contact then penumbra; leftward cast from window.
for (x,y,rx,ry,k) in [(642,646,84,11,.57),(545,653,138,21,.29),(791,694,64,9,.71),(729,699,94,15,.31),(379,708,141,16,.47),(288,701,167,20,.14)]:
    shade(g(x,y,rx,ry),k)
ys=673+.125*(X-180)
under=np.exp(-.5*((Y-ys-4.1)/3.3)**2)*np.clip((X-167)/19,0,1)*np.clip((447-X)/16,0,1)
shade(under,.69)
shade(g(425,704,47,5.1),.59)
shade(g(809,691,53,4.0),.55)
shade(g(645,651,69,4.5),.40)
def ovalband(x,y,rx,ry,drop,base,val):
    arr=[(x+rx*np.cos(t),y+ry*np.sin(t)) for t in np.linspace(0,np.pi,90)]
    m=mask(arr+[(a,b+drop) for a,b in arr[::-1]])
    mat(m,base,val)
    return m
metalv=(-15*g(598,460,24,290)+37*g(660,500,18,320)
       +18*g(696,580,26,81)-20*g(653,570,11,220)+4.3*sm+6*broad+1.1*f+27*g(704,622,13,25)+17*g(649,529,3.8,73))
# Reflections are placed using neighbouring objects as separate causes.
book_bounce=g(574,625,31,9)*(.65+.35*g(581,626,26,10))
ink_bounce=g(710,630,18,8)*(.65+.35*g(704,630,19,10))
def brass(m,extra=0):
    global C
    # Short warm glints interrupted by the turn; keep midtones and the shaded shoulder.
    drift=Y-((618+.0051*(X-665)**2)-.075*(X-665))
    base_glint=41*np.exp(-.5*(drift/2.5)**2)*g(695,624,30,31)*(.8+.11*sm)
    disc_glint=28*g(686,434,19,1.9)
    shaft_glint=20*g(653,513,2.4,38)+13*g(651,376,2.7,18)
    surface=rgb((105,81,44),metalv+extra+base_glint+disc_glint+shaft_glint-9*g(589,608,26,15))
    if not NO_BOOK_NEIGHBOR: surface+=book_bounce[...,None]*np.array([21.,-4.,-7.])
    if not NO_INK_NEIGHBOR: surface+=ink_bounce[...,None]*np.array([-2.,7.,14.])
    mix(m,surface)
# Cast base flares toward a turned foot; soldered cup and disk remain distinct.
ovalband(635,630,104,27,6,(83,58,33),metalv*.75)
m=mask([(531,630),(534,619),(547,605),(568,593),(589,579),(603,563),(609,542),(661,540),(667,562),(681,581),(704,592),(728,606),(739,622),(739,632)]+[(635+104*np.cos(t),631+26*np.sin(t)) for t in np.linspace(0,np.pi,80)])
brass(m,11*g(632,631,65,15)-13*g(633,604,81,8)+11*g(700,593,23,4))
ovalband(635,625,104,29,2.9,(130,98,57),metalv*.87+19*g(704,643,39,20))
brass(ell(636,565,45,13),22)
ovalband(636,557,44,13,6,(64,49,32),metalv*.7)
brass(ell(635,550,36,13),7)
pts=[(y,r) for y,r in [(550,31),(542,29),(517,25),(491,23),(457,23),(434,24),(411,25),(389,24),(368,26),(353,30),(347,29)]]
it=np.array(sorted(pts))
prof=PchipInterpolator(it[:,0],it[:,1]);rad=prof(np.clip(Y,347,550))
metal_long=25*g(649,454,6,111)+5*g(649,499,2.4,32)-10*g(634,451,8,121)-13*g(617,454,6,96)
m=((np.clip((rad-np.abs(X-635))*1.28+.5,0,1))*np.clip(550.5-Y,0,1)*np.clip(Y-346.5,0,1))
brass(m,metal_long)
for cy,rx,ry in [(477,27,6),(450,29,7),(389,26,5)]:
    brass(ell(635,cy+1,rx,ry),-8+metal_long)
    ovalband(635,cy-1,rx,ry,1.8,(132,100,58),metal_long+metalv)
ovalband(635,433,79,16,5.6,(78,56,35),metalv)
brass(ell(635,430,79,17),7+25*g(675,426,35,7))
ovalband(635,430,78,17,2.2,(153,112,68),metalv*.66)
# The stem occludes the rear annulus; the near lip occludes the root.
# Do not repaint the front edge or put the shaft all the way through it.
front=430+16.5*np.sqrt(np.maximum(0,1-((X-635)/79)**2))
far=430-17.5*np.sqrt(np.maximum(0,1-((X-635)/79)**2))
if os.getenv('ESTUDIO_PLATILLO_ANTERIOR')!='1':
    cross=m*np.clip(Y-far+1,0,1)*np.clip(front-2.7-Y,0,1)
    brass(cross,metal_long-11*g(632,437,23,4.0))
mat(mask([(611,369),(609,348),(605,323),(666,321),(663,352),(659,371),(642,376),(622,373)]),(107,76,45),metal_long+metalv)
brass(ell(635,322,35,10),21)
mat(ell(635,322,28,6),(60,44,31),metalv*.68)
# Ivory candle: irregular lip, wick recessed, cooling drips.
wax=mask([(613,325),(610,283),(612,254),(611,223),(613,185),(615,165),(620,158),(627,158),(632,164),(641,163),(647,151),(654,155),(658,165),(657,202),(658,253),(660,290),(659,324),(650,330),(628,331)])
waxv=12*g(654,241,16,177)-49*g(611,252,11,160)-10*g(629,284,10,75)+1.7*sm+1.0*f
mat(wax,(197,179,143),waxv)
mat(ell(635,161,16,4)*wax,(115,92,66),waxv*.47)
def dwick(d):
    pathseg(d,[(635,161),(634,153),(633,146),(635,143)],(39,31,26),3)
    pathseg(d,[(634,152),(634,147),(635,145)],(81,63,46),1)
C=drawing(dwick,.27)
for cx,cy,sx,sy in [(651,175,3.8,18),(621,196,3.4,20),(652,239,2.5,15),(641,184,1.8,13)]:
    mat(wax*g(cx,cy,sx,sy)*.8,(211,198,168),waxv)
    shade(wax*g(cx-3,cy+2,1.55,sy)*.64,.18)
# Book: three independently lit faces, uneven vellum block and lifted boards.
top=[(161,605),(273,547),(287,546),(386,562),(514,580),(522,585),(509,602),(461,648),(445,659),(433,662),(374,654),(246,638),(185,626)]
front=[(187,627),(273,639),(361,654),(431,662),(458,650),(459,680),(447,692),(433,700),(422,699),(336,686),(253,677),(187,665)]
end=[(458,651),(512,588),(522,584),(524,615),(517,625),(459,687)]
booklight=25*g(480,587,131,95)-19*g(173,609,70,100)+3.6*broad+2.5*sm+1.4*f
mat(mask([(155,648),(173,637),(450,675),(523,613),(528,620),(461,694),(432,707),(175,674),(154,660)]),(68,41,33),booklight)
pages=mask(front+[(187,627)])+mask(end)
pages=np.clip(pages,0,1)
mat(mask(rounded(front,[1,3,2,5,3,3,4,5,3,2,2,3])),(179,153,115),booklight-14*g(415,690,98,13)+4*drag)
mat(mask(rounded(end,[1,3,5,3,4,2])),(146,124,94),booklight-25*g(519,613,28,37)+4*drag)
def bands(d):
    for j in range(13):
        a=j/13
        x1=188+rng.integers(1,20); x2=431-rng.integers(1,12)
        pts=[(x1,628+36*a+.142*(x1-187)),(281,642+36*a+rng.uniform(-1,1)),(363,652+36*a+rng.uniform(-1.7,1.7)),(x2,661+37*a-.142*(433-x2))]
        k=rng.integers(-15,33)
        pathseg(d,pts,(125+k,101+k,75+k))
        pathseg(d,[(435,660+37*a),(459,651+36*a),(483,624+39*a),(521,585+36*a)],(130+k,104+k,78+k))
before_bands=C
lines=drawing(bands,.28)
# Fade interrupted page strokes into the actual page block rather than draw beyond it.
grainroll=(.65+.24*np.cos(.017*X+.18*Y))*(.80+.20*g(426,678,72,16))
envelope=pages*grainroll
C=before_bands+(lines-before_bands)*envelope[...,None]
m=mask(rounded(top,[4,6,6,1,4,5,4,4,4,6,2,2,1]))
cover=booklight+4*sm+2.7*f+2.1*drag+11*g(426,594,111,43)
cover+=5*g(231,632,50,5)+6*g(451,645,43,9)-5*g(322,592,72,22)
mat(m,(112,53,43),cover)
mat(mask([(160,605),(187,626),(433,661),(459,650),(459,654),(433,670),(180,636),(157,618)]),(104,54,42),cover-3)
mat(mask([(155,604),(162,599),(186,611),(193,624),(187,658),(174,671),(156,654),(151,627)]),(88,44,38),cover-5)
def gild(d):
    for a,col in [(0,(165,104,66)),(1,(132,79,50))]:
        for pts in [[(180,602+a*4),(278,551+a*4),(511,584+a*3)],[(196,621+a*3),(432,656+a*3),(455,646+a*3),(511,584+a*3)]]:
            # Broken tooling, not an uninterrupted golden strip.
            for (p,q) in zip(pts,pts[1:]):
                for k in range(17):
                    t=k/17; e=t+rng.uniform(.022,.058)
                    pathseg(d,[(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t),(p[0]+(q[0]-p[0])*e,p[1]+(q[1]-p[1])*e)],col)
    for x,y in [(160,610),(157,630),(162,648),(174,660),(189,630),(433,663),(517,583)]:
        for j in range(7):
            a=x+rng.normal(0,2);b=y+rng.normal(0,2)
            pathseg(d,[(a,b),(a+rng.uniform(.6,3),b-.6)],(149,88,58))
C=drawing(gild)
for cx,cy,sx,sy,blend in [(273,549,6,4,.72),(522,585,7,10,.88),(435,694,8,7,.91),(189,651,7,14,.60)]:
    tame_edge(cx,cy,sx,sy,1.9,blend)
# Hand-glazed ceramic: preserve the facet layout, soften selected turns and glaze.
p0=[(737,616),(739,609),(756,591),(765,588),(817,580),(831,579),(862,590),(874,594),
    (884,604),(889,614),(889,618),(870,632),(854,640),(808,647),(791,647),(766,640),(751,635),(742,627)]
faces=[
 ([(737,616),(742,626),(751,635),(767,640),(791,647),(791,674),(789,688),(784,690),(752,682),(741,673),(736,659)],-26),
 ([(791,647),(807,645),(839,641),(854,640),(856,664),(853,680),(841,687),(818,690),(784,690),(789,681)],3),
 ([(854,640),(869,634),(889,616),(891,636),(887,655),(882,666),(874,674),(854,681),(856,664)],27)]
for xx,yy,kk in [(756,678,-13),(795,690,2),(856,680,12)]:
    shade(g(xx,yy+4,10,2.7),.58)
    mat(ell(xx,yy,8.5,6.1),(96,110,107),kk+5*sm)
    mat(g(xx+2,yy+2,3,1.4)*ell(xx,yy,8.5,6.1),(156,153,129),kk+3*f)
glaze_face=np.zeros_like(X)
for pv,val in faces:
    face=mask(pv);glaze_face=np.maximum(glaze_face,face)
    mat(face,(125,139,143),val+19*g(872,639,27,42)+3.3*sm+2.2*f+3*broad)
    for y in [639,675]:
        band=face*g(np.mean([x for x,_ in pv]),y,35,1.6)*(0.27+.11*sm)
        mat(band,(45,69,90),9*sm)
m=mask(p0)
mat(m,(166,172,160),19*g(868,597,38,25)+3*sm+2.6*f-16*g(766,634,68,17))
# A shaped mouth; pinhole openings are inset and get a tiny return of glaze.
mouth=mask([(782,610),(784,604),(791,600),(803,597),(823,596),(837,599),(847,605),(850,611),
            (846,618),(838,622),(823,626),(805,624),(791,619),(786,615)])
mat(mouth*m,(64,94,105),14*g(843,602,14,9)+7*sm)
inner=mask([(787,608),(793,605),(806,601),(826,600),(837,603),(844,607),(845,612),(837,617),
            (825,620),(806,620),(794,617),(790,613)])
mat(inner,(25,37,43),11*g(835,604,13,3)+4*sm)
pool=ell(817,613.1,24.3,5.9)*inner
mat(pool,(17,25,30),1.3*f+4*g(827,616,13,4))
# Ink gets its own very small reflection below the lip; avoid a constant white oval.
mat(pool*g(824,614.7,10.5,.71),(85,103,107),f)
mat(inner*g(805,616,4.7,.65),(57,74,79),sm)
for i,(cx,cy,rx,ry) in enumerate([(769,612,6,3),(788,594,6,2.7),(852,597,5.5,2.4),(872,611,6,3.7),(856,627,5,3.5)]):
    mat(ell(cx,cy,rx,ry)*m,(70,91,100),6*sm)
    mat(ell(cx-.65,cy+.6,rx*(.71+.035*i),ry*.62)*m,(32,51,59),6*g(cx+3,cy,4,3))
    mat(ell(cx+rx*.22,cy-ry*.68,rx*.41,1.02)*m,(171,185,173),3*sm+9*g(cx,cy,5,4))
# Isolated enamel lights, never the entire perimeter. Unequal warmth and lengths.
for x,y,sx,sy,rgbv in [(835,597,6.0,.95,(210,219,207)),(848,605,3.3,1.1,(203,218,210)),
                        (867,629,4.9,1.2,(214,220,203)),(877,623,5.5,1.0,(200,211,197)),
                        (858,638,2.3,2.9,(183,197,187)),(851,654,2.3,8.0,(176,197,194))]:
    mat(g(x,y,sx,sy)*np.maximum(m,glaze_face)*.72,rgbv,3.5*f)
# Brown body shows in a few tiny chips; colour is not painted onto all corners.
for x,y,sx,sy,amp in [(749,633,2.8,.85,.58),(856,639,2.4,1.02,.66),(872,594,2.6,1.05,.46),(784,690,2.6,1.33,.68)]:
    mat(g(x,y,sx,sy)*np.maximum(m,glaze_face)*amp,(137,107,82),5*sm)
# Motif painted in multiple deposits with uneven edges and lost tips.
def motifs(d):
    patterns=[
        (760,657,[(0,-5,2.8,4.0),(-5,-1,3.5,2.1),(5,0,2.6,3.1),(-1,5,2.2,3.0)]),
        (817,666,[(0,-6,3.1,3.8),(-7,1,3.6,2.3),(5,-1,2.2,2.7),(1,5,3.3,3.1),(6,7,2.3,2.3)]),
        (872,653,[(-2,-6,2.0,3.8),(-6,0,2.7,2.1),(4,-4,2.3,3.5),(1,4,2.6,2.3)])]
    brush=np.random.default_rng(411)
    for cx,cy,spots in patterns:
        pathseg(d,[(cx-4,cy+9),(cx,cy+3),(cx+1,cy-3)],(61,89,108),1)
        for dx,dy,sx,sy in spots:
            x,y=cx+dx,cy+dy
            t=np.linspace(0,2*np.pi,13)
            pts=[(x+sx*np.cos(z)*brush.uniform(.68,1.23),y+sy*np.sin(z)*brush.uniform(.72,1.19)) for z in t]
            d.polygon(pts,fill=(56,87,111))
            d.ellipse((x-sx*.53,y-sy*.58,x+sx*.55,y+sy*.41),fill=(43,70,95))
            if dx<0:pathseg(d,[(x,y-sy*.8),(x+1,y-sy*.2)],(75,107,128))
C=drawing(motifs,.34)
# Lose the light at three turns, keep the shadow-side edges and the holes definite.
for x,y,sx,sy,radius,w in [(790,668,3.8,19,2.4,.94),(854,665,3.9,13,2.9,.86),
                            (853,639,8.0,2.9,2.0,.62),(747,634,5.0,4.0,1.6,.68)]:
    tame_edge(x,y,sx,sy,radius,w)
# Fired ceramic: pigment lies under the glaze and is independent of specular light.
# All accents are hand located; the museum photograph provides material cues only.
def traced(xs,ys,w):
    curve=PchipInterpolator(xs,ys)(np.clip(X,xs[0],xs[-1]))
    end=np.clip((X-xs[0])/3,0,1)*np.clip((xs[-1]-X)/3,0,1)
    return end*np.exp(-.5*((Y-curve)/w)**2)
def side_gleam(ys,xs,sx):
    curve=PchipInterpolator(ys,xs)(np.clip(Y,ys[0],ys[-1]))
    end=np.clip((Y-ys[0])/4,0,1)*np.clip((ys[-1]-Y)/4,0,1)
    return end*np.exp(-.5*((X-curve)/sx)**2)
front_edge=traced([742,755,772,792,819,850,870,887],
                  [628,638,644,651,648,643,636,622],2.7)
foot_edge=traced([750,769,786,806,825,844,864,883],
                 [681,685,687,688,687,684,676,663],2.6)
glaze_deposit=np.clip((.65+.14*sm+.12*drag)*(front_edge+foot_edge),0,.87)
mat(glaze_face*glaze_deposit,(39,74,107),12*g(878,630,19,44)+8*sm+3*f)
# Uneven cobalt drifts down the rounded hinge where the glaze thickened.
for yy,xx,ww,a1 in [([646,656,668,682,688],[791,792,790,789,787],2.65,.42),
                     ([640,648,655,670,681],[854,855,853,855,853],2.2,.43)]:
    line=side_gleam(yy,xx,ww)
    mat(line*glaze_face*a1*np.clip(.7+.24*sm,0,1),(32,64,100),8*sm+3*f)
# There is one tall reflected window to the right, with a broad tinted skirt and
# shorter pale cores where curved patches face it. No mirror or outline.
spark=float(os.getenv('ESTUDIO_FUERZA_ESMALTE','1'))
facet=side_gleam([628,637,646,659,674],[881,875,873,872,867],2.5)
splash=side_gleam([639,647,654,660],[864,862,860.5,861.5],1.08)
roll=traced([819,830,843,852,860,870,880],[640,639,638,637,634,629,624],1.07)
mouth_arc=traced([830,838,844,849,852],[597,598,602,606,610],.87)
guard=np.clip(1.-gaussian_filter(inner,.85)*1.12,0,1)
mat(glaze_face*facet*.37*spark,(202,222,212),6*sm)
mat(glaze_face*facet*np.clip(.69+.19*sm,0,1)*.76*spark,(241,240,214),3*f)
mat(glaze_face*splash*.58*spark,(211,226,223),4*sm)
mat(np.maximum(glaze_face,m)*roll*np.clip(.62+.23*sm,0,1)*.71*spark,(239,232,203),4*f)
mat(m*guard*mouth_arc*.67*spark,(232,233,208),4*f)
# Chip interrupts the finish near a lower corner. Body stays warm even with light off.
chip=mask([(782,685),(785,683),(790,684),(793,688),(788,689),(784,688)])*glaze_face
mat(chip*.73,(139,117,88),5*sm+2*f)
if QUILL:
    # Thin shaft enters the actual ink pool; shorter, unequal barbs on each side.
    def quill(d):
        spine=lambda t:(816+75*t+17*t*t,613-140*t-10*t*t)
        v=np.array([.84,.54]); pr=np.random.default_rng(786)
        def boundary(t, side):
            x0,y0=spine(t)
            width=(18.0 if side>0 else 13.5)*np.sin(np.pi*(t-.40)/.6)**.72
            j=.8*np.sin(23*t)+.85*np.sin(63*t)
            return np.array([x0,y0])+side*(width+j)*v
        tt=np.linspace(.403,.997,45)
        for side,col in [(1,(122,113,96)),(-1,(98,94,83))]:
            polygon=[tuple(boundary(t,side)) for t in tt]+[spine(t) for t in reversed(tt)]
            d.polygon(polygon,fill=col)
        for j,t in enumerate(np.linspace(.414,.981,43)):
            for side in (-1,1):
                stop=min(.997,t+pr.uniform(.029,.074))
                a=np.array(spine(t));b=boundary(stop,side)
                level=pr.integers(-17,24)
                color=tuple(np.clip(np.array((126,118,101) if side>0 else (109,105,91))+level,0,255))
                pathseg(d,[a,a*.48+b*.52+[1,-2],b],color)
        pathseg(d,[spine(t) for t in np.linspace(.0,.992,25)],(167,142,104),2)
        pathseg(d,[spine(t) for t in np.linspace(.0,.14,9)],(46,45,38),2)
    C=drawing(quill,.24)
# Very small scratches and rubbed patches, concentrated at handling and hinges.
def accents(d):
    for x,y,sx,sy,col,n in [(667,583,13,12,(155,120,75),25),(644,449,7,41,(153,112,63),21),(852,653,12,16,(169,175,161),16)]:
        for j in range(n):
            a,b=x+rng.normal(0,sx*.49),y+rng.normal(0,sy*.46)
            c=C[int(b),int(a)]
            k=np.array(col)*.4+c*.6
            pathseg(d,[(a,b),(a+rng.uniform(.4,2.0),b+rng.uniform(-1,1.4))],np.clip(k,0,255).astype(int),1)
C=drawing(accents)
# Local paper tooth and vignette, not a global sharpen.
C*=1-.09*(1-g(573,453,550,461))[...,None]
out=sys.argv[1] if len(sys.argv)>1 else 'BODEGON_ESCRITORIO.jpg'
get('color').save(out,quality=92,optimize=True)
if len(sys.argv)>2: get('value').save(sys.argv[2],quality=90,optimize=True)
