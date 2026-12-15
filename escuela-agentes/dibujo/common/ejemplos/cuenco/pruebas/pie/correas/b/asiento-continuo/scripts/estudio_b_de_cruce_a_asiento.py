"""Repaint B continuously from A's overlap into its receiving footbed.
The reference is used only for notes, visual verification and the comparison panel.
"""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
entry,materials,source,previous,out=map(lambda s:Path(s).resolve(),sys.argv[1:6])
original_argv=sys.argv
try:
    sys.argv=list(map(str,[entry,materials,source]))
    src=entry.read_text().split('\nbest=int')[0];h={};exec(compile(src,str(entry),'exec'),h)
finally:sys.argv=original_argv
ref=h['ref']; base=Image.open(previous).convert('RGB'); a=np.asarray(base,dtype=float); W=np.array([.213,.715,.072]);L=a@W
X,Y,top,shelf,wall=[h['g'][k] for k in ('X','Y','top','shelf','wall')]
A,C,D=[h[k] for k in ('A','C','D')]
out.mkdir(exist_ok=True,parents=True)
rng=np.random.default_rng(878)
def noise(s):
    v=gaussian_filter(rng.standard_normal(L.shape),s);return v/v.std()
n0=noise((.52,1.3));n1=noise((1.7,4.1));n2=noise((2.8,8.5));grain=noise(.40)
def G(z,s):return np.exp(-.5*(z/s)**2)
def S(z):
    z=np.clip(z,0,1);return z*z*(3-2*z)
def spl(points):
    xs,ys=map(np.asarray,zip(*points));return PchipInterpolator(xs,ys)(np.clip(X,xs[0],xs[-1]))
# In the wide registration B emerges behind A earlier than in our old arm.
# At about x1140 the two observed rails are y281 and y319; at x1180
# the tail has a broad turn (around y308 to y346), not a tapered spike.
# The furthest edge blends into the receiver; its hidden anchorage is unknown.
hi=[(1082,269),(1097,271),(1113,274),(1129,278),(1144,284),(1160,291),(1175,301),(1186,309),(1197,319),(1204,332),(1206,338)]
lo=[(1082,303),(1097,304),(1113,309),(1129,315),(1144,321),(1160,332),(1175,343),(1186,347),(1197,345),(1204,341),(1206,338)]
sep=np.array([7.4,-1.45,-7.3])
def paint(name,shoulder,seat,texture):
    joined=name in ('879','880'); rough=name=='880'
    uh=[(1061,281),(1068,277),(1076,273)]+hi if joined else hi
    lh=[(1061,283),(1068,291),(1076,300)]+lo if joined else lo
    upper=spl(uh)+shoulder*G(X-1111,28)-seat*G(X-1187,14)
    if rough: upper+=3.8*G(X-1090,14)
    lower=spl(lh)-.35*shoulder*G(X-1112,23)+seat*G(X-1188,13)
    # Guard the crossing, ankle and heel. Preserve A right down to its mask edge.
    protect=(A>.13)|(C>.13)|(D>.13)
    safe=(X>=(1061 if joined else 1082))&(X<=1210)&(Y>=255)&(Y<=361)&(~protect)
    piece=S((Y-upper+.45)/1.25)*S((lower-Y+.45)/1.35)*S((1206-X)/3.2)*safe
    if joined:
        piece*=S((X-1061)/13)
        # lower the flat pre-shelf corner while keeping a legible seat
        piece*=1-.60*G(X-1204,3.8)*G(Y-338,3.2)
    u=np.clip((Y-upper)/np.maximum(lower-upper,1),0,1)
    oldh=h['B']
    # Read a local clean field from the existing study. No pixel from original
    # goes into the artwork. Only fill the old test footprint outside new B.
    prevtip=G(X-1180,9)*G(Y-339,8)
    clean=192-13*G(X-1200,19)+4.0*n0+2.7*n1-24*S((Y-top+10)/12)
    alpha=(np.maximum(oldh,.70*prevtip)*(1-piece))*safe
    q=a+.78*alpha[...,None]*(clean[...,None]+sep-a)
    # Model the broad face and the lower turn of the same piece, with irregular
    # wear and pencil paper breaks. Do not copy A's finish into B.
    face=157+13*G(u-.23,.22)-20*G(u-.86,.115)-12*G(X-1099,9)-14*G(X-1198,13)
    face+=6.2*G(u-.07,.05)*(1-.4*G(X-1164,12))
    wear=np.zeros_like(L); stitches=wear.copy()
    for x,z,w in [(1114,.40,7),(1133,.49,9),(1156,.59,12),(1177,.66,8),(1190,.57,6)]:
        wear+=(13+4*n1)*G(X-x,w)*G(u-z+.011*(X-x),.105)
        wear-=(8+3*n1)*G(X-x-4,w)*G(u-z-.18,.073)
    for i,x in enumerate([1101,1111,1119,1129,1136,1144,1153,1165,1175,1182,1190,1197]):
        for edge in (.105,.85):
            if (i,edge) in [(2,.105),(6,.85),(8,.105)]:continue
            u0=u-edge
            dx=X-x-(.9 if edge<.2 else -.7)*u0*6
            stitches+=-22*G(dx+.68,.72)*G(u0,.026)+18*G(dx-.76,1.3)*G(u0-.018,.022)
    graphite=(3.0*n0+4.4*n1+3.1*n2+np.where(grain>.75,3,-.6))*texture
    target=face+graphite+stitches+wear*texture
    if rough:
        # A mottled slab is not leather. Add irregular, oblique small worn
        # facets using separate face and turned-edge intensities, and lose the
        # resulting edge above the buried seat.
        marks=np.zeros_like(L)
        for cx,zu,xt,yt,amp in [(1109,.40,8,.060,10),(1127,.22,10,.055,12),
                (1141,.53,5,.075,-10),(1156,.40,6,.067,11),(1173,.73,12,.061,-10),
                (1180,.39,10,.058,12),(1191,.62,5,.041,-15)]:
            dx=X-cx
            marks+=amp*G(dx,xt)*G(u-zu-.017*dx,yt)*(1+.37*n0)
        target+=marks+8*n0*(.48+.52*S((u-.38)/.43))+np.where(grain>.82,4.4,-1.2)
        target+=-12*G(X-1192,9)*G(u-.86,.043)+11*G(X-1182,9)*G(u-.7,.056)
    q=q+.95*piece[...,None]*(target[...,None]+sep-q)
    contact=S((Y-lower+.8)/2.3)*G(Y-lower-2.65,3.8)*S((X-1135)/18)*S((1210-X)/8)*safe
    band=(.78+.22*n1)*(-23*contact)+7*G(X-1195,8)*G(Y-lower-5.3,1.2)*(shelf>.1)*safe
    q+=band[...,None]
    q=np.uint8(np.rint(np.clip(q,0,255))); d=np.any(q!=a,axis=-1)
    assert not np.any(d&~safe), 'protection breach'
    print(name,int(d.sum()),int((d&(piece>.45)).sum()),int((d&(shelf>.16)).sum()),round(float(np.median(q[piece>.65]@W)),2))
    return Image.fromarray(q),d
variants=[]
for tag,sh,se,tex in [('875',2.4,-1.2,.60),('876',-1.6,.65,.76),('877',0,1.55,1.02),('878',-1.0,1.10,.85),('879',-.65,.32,.96),('880',-.65,.30,1.08)]:
    variants.append((tag,*paint(tag,sh,se,tex)))
assert len({im.tobytes() for _,im,_ in variants})==len(variants)
label,chosen,d=variants[-1]
red=np.asarray(base).copy();red[d]=[229,31,43];red=Image.fromarray(red)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def crop(im,b):return im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(b)))
def paste(panel,im,label,x,y,w,h,near=False):
    ImageDraw.Draw(panel).text((x+4,y),label,font=f,fill='#38291f')
    rt=min(w/im.width,h/im.height)
    p=im.resize((round(im.width*rt),round(im.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.LANCZOS)
    panel.paste(p,(x+4,y+22))
P='PIE_B_CRUCE_Y_ASIENTO_'
panel=Image.new('RGB',(960,885),'#f4ede3')
for i,(tag,im) in enumerate([('Original',ref),('874 · Control',base)]+[(tag,im) for tag,im,_ in variants]+[(label+' / Original · 50 %',Image.blend(chosen,ref,.5)),('Rojo / Red vs 874',red)]):
    x,y=i%3*320,i//3*295
    paste(panel,im,tag,x,y,310,186)
    paste(panel,crop(im,(1074,258,1220,367)),'Cruce y asiento / Crossing and seat',x,y+215,310,58)
panel.save(out/(P+'COTEJO.jpg'),quality=92,optimize=True)
panel=Image.new('RGB',(1040,375),'#f4ede3')
for i,(tag,box) in enumerate([('B y vecinos / B and adjacent features',(1062,260,1225,368)),
 ('Remate y fibras / Seat and fibres',(1153,315,1210,371))]):
    ImageDraw.Draw(panel).text((4,i*184+3),tag,font=f,fill='#38291f')
    for j,(k,im) in enumerate([('Original',ref),('874',base),(label,chosen),('Rojo / Red vs 874',red)]):
        paste(panel,crop(im,box),k,j*260,i*184+25,250,124,True)
panel.save(out/(P+'MICRORRECORTES.png'),optimize=True)
chosen.save(out/(P+'ESTUDIO.png'),optimize=True)
