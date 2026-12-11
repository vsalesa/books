"""Original still life. No source pixels; deterministic brush/material study."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
import sys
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
wood=1.6*drag+2.7*sm+4.5*broad+2.4*np.sin(Y*.29+1.6*broad+.004*X)+1.2*f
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
heights=2.7*g(312,720,81,39)-1.4*g(402,782,78,32)
phase=(Y-.31*X+8*np.sin(X*.016))*0.082+heights
crease=np.sin(phase)+.27*np.sin(phase*1.72+.012*X)
fold=(8*crease+17*np.clip(crease,0,2)**1.5-21*np.clip(-crease,0,2)**1.45)*(.55+.42*g(240,778,176,91))
shade(gaussian_filter(cloth,6),.25)
mat(cloth,(59,65,68),fold+12*g(440,729,295,139)+1.3*f+1.7*sm)
warp=1.05*np.sin(.99*X+.09*crease*Y)+1.2*np.sin(1.4*Y-.2*X+3*crease)
mat(cloth*.63,(59,65,68),fold+12*g(440,729,295,139)+1.3*f+1.7*sm+warp)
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
def brass(m,extra=0):mat(m,(103,77,43),metalv+extra)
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
top=[(161,605),(274,545),(523,581),(460,650),(433,662),(187,627)]
front=[(187,627),(433,662),(460,650),(459,687),(433,700),(187,665)]
end=[(460,650),(523,581),(525,619),(459,687)]
booklight=25*g(480,587,131,95)-19*g(173,609,70,100)+3.6*broad+2.5*sm+1.4*f
mat(mask([(155,648),(173,637),(450,675),(523,613),(528,620),(461,694),(432,707),(175,674),(154,660)]),(68,41,33),booklight)
pages=mask(front+[(187,627)])+mask(end)
pages=np.clip(pages,0,1)
mat(mask(front),(179,153,115),booklight-14*g(415,690,98,13)+4*drag)
mat(mask(end),(146,124,94),booklight-25*g(519,613,28,37)+4*drag)
def bands(d):
    for j in range(13):
        a=j/13
        x1=188+rng.integers(1,20); x2=431-rng.integers(1,12)
        pts=[(x1,628+36*a+.142*(x1-187)),(281,642+36*a+rng.uniform(-1,1)),(363,652+36*a+rng.uniform(-1.7,1.7)),(x2,661+37*a-.142*(433-x2))]
        k=rng.integers(-15,33)
        pathseg(d,pts,(125+k,101+k,75+k))
        pathseg(d,[(435,660+37*a),(459,651+36*a),(483,624+39*a),(521,585+36*a)],(130+k,104+k,78+k))
C=drawing(bands,.28)
m=mask(top)
cover=booklight+4*sm+2.7*f+2.1*drag+11*g(426,594,111,43)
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
# Hand-glazed ink pot: three visible facets and uneven worn rim.
p0=[(737,614),(761,588),(830,579),(876,595),(891,616),(856,640),(791,647),(750,634)]
faces=[([(737,614),(750,634),(791,647),(789,691),(749,681),(736,662)],-27),
 ([(791,647),(856,640),(856,681),(841,689),(789,691)],4),
 ([(856,640),(891,616),(890,654),(879,673),(856,681)],31)]
# Feet are under the pot, not decorations that float over its face.
for xx,yy,kk in [(756,678,-13),(795,690,2),(856,680,12)]:
    shade(g(xx,yy+4,10,2.7),.58)
    mat(ell(xx,yy,8.5,6.1),(96,110,107),kk+5*sm)
    mat(g(xx+2,yy+2,3,1.4)*ell(xx,yy,8.5,6.1), (156,153,129),kk+3*f)
for (pv,val) in faces:
    m=mask(pv);mat(m,(124,139,145),val+20*g(872,639,27,42)+3.3*sm+2.2*f+3*broad)
    for y in [639,675]:
        # Sparse pigment pooled unevenly along the molded face.
        band=m*g(np.mean([x for x,_ in pv]),y,35,1.6)*(0.27+.11*sm)
        mat(band,(45,69,90),9*sm)
m=mask(p0)
mat(m,(164,174,166),14*g(865,591,42,30)+2.7*sm+3.1*f-14*g(774,631,72,17))
mat(ell(816,611,35,16)*m,(75,99,111),15*g(834,602,18,10)+2*sm)
mat(ell(815,609,29,12)*m,(26,38,44),3*f+9*g(830,610,15,5))
mat(ell(818,608,22,6)*m,(20,29,34),2*f)
for cx,cy,rx,ry in [(769,612,6,3),(788,594,6,2.7),(852,597,5.5,2.4),(872,611,6,3.7),(856,627,5,3.5)]:
    mat(ell(cx,cy,rx,ry)*m,(63,91,108),3.7*sm)
    mat(ell(cx,cy+1,rx*.74,ry*.68)*m,(30,51,66),5*g(cx+3,cy,4,3))
ovalband(818,612,32,13.2,1.7,(186,189,169),2.6*sm+8*g(830,614,17,10))
def motifs(d):
    for cx,cy in [(761,656),(819,664),(872,651)]:
        for dx,dy in [(-8,-3),(-4,-7),(0,-5),(3,2),(4,6),(6,3),(2,8)]:
            k=rng.integers(-7,9)
            x,y=cx+dx,cy+dy
            d.ellipse((x-2,y-2,x+2,y+2),fill=(49+k,76+k,98+k))
        pathseg(d,[(cx-6,cy+9),(cx,cy+4),(cx+6,cy-6)],(61,90,110),1)
C=drawing(motifs,.28)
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
get('color').save(sys.argv[1] if len(sys.argv)>1 else 'BODEGON_ESCRITORIO.jpg',quality=92,optimize=True)
if len(sys.argv)>2: get('value').save(sys.argv[2],quality=90,optimize=True)
