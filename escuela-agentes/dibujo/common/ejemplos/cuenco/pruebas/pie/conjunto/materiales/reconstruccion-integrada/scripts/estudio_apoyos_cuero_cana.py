"""Rebuild leather, seat and layered cane together. Reference is diagnostic only."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter,distance_transform_edt
from scipy.interpolate import PchipInterpolator

entry,materials,reference,out=map(lambda s:Path(s).resolve(),sys.argv[1:5])
saved=sys.argv
try:
    sys.argv=list(map(str,[entry,materials,reference]))
    g={}
    src=entry.read_text().split('\nbest=int')[0]
    exec(compile(src,str(entry),'exec'),g)
finally:
    sys.argv=saved
out.mkdir(parents=True,exist_ok=True)
base,ref=g['base'],g['ref']; a=np.asarray(base,dtype=float); W=np.array([.213,.715,.072])
L=a@W; X,Y,top,wall,shelf,v=[g['g'][k] for k in ('X','Y','top','wall','shelf','v')]
rng=np.random.default_rng(873)
def G(z,s):return np.exp(-.5*(z/s)**2)
def S(z):
    z=np.clip(z,0,1);return z*z*(3-2*z)
def pulse(z,l,h,k):
    return S((z-l)/k)*S((h-z)/k)
def line(knots):
    x,y=map(np.asarray,zip(*knots));return PchipInterpolator(x,y)(np.clip(X,x[0],x[-1]))
def noise(y,x):
    q=gaussian_filter(rng.standard_normal(L.shape),(y,x));return q/q.std()
# Original and study inspected separately: at x=935/1060/1100 the lip and
# platform join at about y=402/398/389 in original but 403/395/382 in the study.
# Do not move silhouette: accommodate a stronger interior turn in available space.
crest=line([(900,397),(925,401),(951,405),(985,407),(1016,405),(1052,400),
 (1080,395),(1106,385),(1141,373),(1180,359),(1210,351),(1242,344),(1264,338),(1292,326)])
crest=np.clip(crest,top-5,top+3)
long=noise(.72,4.0); knots=noise(1.7,3.8); mottled=noise(2.2,6); paper=noise(.40,.58)
sepia=np.array([7.4,-1.45,-7.3])
def coat(mask,kind):
    # Three hand-selected cross sections along each piece. Macro values are
    # inferred from these planes, not from raster samples of the reference.
    dist=distance_transform_edt(mask>.26)
    d=np.zeros_like(L); gsh=np.zeros_like(L); wear=np.zeros_like(L); loops=np.zeros_like(L)
    if kind=='A':
        faces=[(990,282,27,6,9),(1037,269,22,9,10),(1059,299,11,27,13),
               (1078,332,13,22,10),(1088,363,9,12,8)]
        darks=[(957,298,23,4,26),(1041,314,8,18,16),(1062,355,10,16,20),(1089,374,14,6,28)]
        tracks=[[(939,304),(960,290),(987,278),(1010,270),(1038,267),(1058,280),(1072,303),(1086,337),(1097,365)],
                [(1008,295),(1030,294),(1047,306),(1051,327),(1057,351),(1060,371)]]
    elif kind=='B':
        faces=[(1104,296,14,7,9),(1136,306,16,6,14),(1161,321,11,6,11)]
        darks=[(1099,305,16,6,20),(1141,321,13,7,15),(1176,336,9,6,29)]
        tracks=[[(1096,288),(1118,292),(1144,303),(1167,319),(1178,334)],
                [(1110,309),(1134,314),(1158,328),(1177,340)]]
    else:
        faces=[(1258,243,6,13,12),(1270,276,6,19,14),(1274,307,5,11,11)]
        darks=[(1245,225,7,9,23),(1264,271,6,18,18),(1252,320,9,5,26)]
        tracks=[[(1257,237),(1264,255),(1271,277),(1278,301),(1274,314)],
                [(1251,252),(1259,274),(1263,298),(1255,319)]]
    for x,y,w,h,amp in faces:d+=amp*G(X-x,w)*G(Y-y,h)
    for x,y,w,h,amp in darks:gsh-=amp*G(X-x,w)*G(Y-y,h)
    for i,(x,y,w,h,amp) in enumerate(faces):
        transverse=(Y-y)-(.25 if i%2 else -.36)*(X-x)
        wear+= (8.5+4*knots)*G(transverse,2.4)*G(X-x,w*.62)
    for track in tracks:
        pg=np.array(track,float); lens=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pg,axis=0),axis=-1))]
        for t in np.arange(6,lens[-1]-3,5.7):
            t+=rng.uniform(-1.4,1.3); x,y=[np.interp(t,lens,pg[:,k]) for k in range(2)]
            if rng.random()<.14:continue
            u0=np.array([np.interp(t+1,lens,pg[:,k])-np.interp(t-1,lens,pg[:,k]) for k in range(2)])
            u0=u0/max(np.linalg.norm(u0),.01); dx=X-x;dy=Y-y
            u=dx*u0[0]+dy*u0[1]; w=-dx*u0[1]+dy*u0[0]
            hole=-24*G(u+.85,.66)*G(w,.64)
            thread=(17+rng.uniform(-5,7))*G(u-.74,1.25)*G(w-.32*u-.64,.51)
            loops+=hole+thread-7*G(u-.74,1.43)*G(w-.32*u-.05,.68)
    dark_edge=-11*G(dist-1.6,1.35)
    target=157+d+gsh+dark_edge+wear+loops+3.3*mottled+2.7*knots+1.9*paper
    return target,mask
leather={k:coat(g[k],k) for k in ('A','B','D')}
blocked=np.maximum.reduce([g[k] for k in ('A','B','C','D')])>.19
z=Y-crest
near=(shelf>.08)|(wall>.07)|((Y>=top-1.55)&(Y<=top+3.4))
keep=near&~blocked&(v<.94)&(Y>=np.where(shelf>.08,Y,top-1.55))
def sole(mode):
    # Rebuild platform and side as different materials on either side of one
    # ledge. Bundles track the curve but terminate, overlap and vary in depth.
    platform=179+3.8*mottled+2.1*paper-12*G(z+4.0,2.0)*(
      G(X-1062,13)+G(X-1164,12)+G(X-1250,23))
    face=163+3.4*knots+5.4*long+1.7*paper+3.7*mottled
    fabric=np.zeros_like(L)
    for i,(s,e,amp,sl) in enumerate([(902,929,11,.17),(919,961,12,-.07),(949,990,15,.07),
       (974,1023,12,-.056),(1002,1046,10,.12),(1031,1076,14,.095),(1057,1118,13,-.018),
       (1092,1138,11,.08),(1122,1171,9,.012),(1153,1205,13,-.062),(1190,1244,11,.067),
       (1229,1267,15,-.086),(1250,1283,13,.08),(1270,1295,10,-.1)]):
       along=pulse(X,s,e,8); rid=((z-(4.8+i%3)*1.1)-(X-(s+e)*.5)*sl)
       fabric+=amp*along*(G(rid-1.4,.95)-.95*G(rid-3.1,1.3))
       fabric+=4*along*G(rid-5.0,.62)
    face+=fabric+8*G(z-1.7,1.3)-7*G(z-8.5,2.8)
    ridge=(15+5*knots+2*long)*G(z-.75,1.22)-(11+4*mottled)*G(z-2.9,1.9)
    stitches=np.zeros_like(L)
    for x in [909,916,929,944,958,971,980,991,1005,1018,1032,1044,1059,1069,1086,1100,1117,1134,1146,1157,1170,1188,1205,1219,1232,1245,1257,1272,1283]:
       rz=z-rng.uniform(-.8,1.25); dx=X-x
       if x in (1059,1170,1257):continue # occluded by seating of leather
       stitches+=27*G(dx-.38*rz,.72)*G(rz,2.05)-20*G(dx+.64,.63)*G(rz+2.10,.63)
       stitches-=8*G(dx-1.08-.38*rz,.86)*G(rz-.64,1.95)
    mix=S((z+2.3)/5.3); target=platform*(1-mix)+face*mix+ridge+stitches
    if mode=='panels':
        env=np.maximum.reduce([pulse(X,899,1017,11),pulse(X,1036,1134,12),pulse(X,1188,1296,15)])
    else: env=pulse(X,899,1296,12)
    alpha=keep*env*np.clip(np.maximum.reduce([shelf,wall,G(Y-top,1.75)]),0,1)*S((.94-v)/.15)
    return target,alpha
def dry_cues():
    # A and B have different directional fields: no shared diagonal overlay.
    # Pressure varies in groups; clear specks represent unmarked paper in dark
    # regions, not evenly bright flecks sprinkled across the picture.
    rub=np.zeros_like(L); a0=np.zeros_like(L)
    for k,c in [('A',58),('B',18),('D',77)]:
        dx=np.cos(np.deg2rad(c));dy=np.sin(np.deg2rad(c))
        a0=X*dx+Y*dy; b0=-X*dy+Y*dx
        slope=b0+.29*np.sin(.22*a0)+.46*np.cos(.083*a0)
        broken=.5+.5*np.cos(.42*a0+.7*mottled)
        rub+=g[k]*(8*long*G(np.sin(1.11*slope),.40)*broken
                   +8*knots+4.2*mottled + np.where(paper>.76,5,-2))
    texture=(wall>.10)*np.clip(wall,0,1)*(
        7.5*long+6.6*knots+2*paper-6*G((v-.74),.1))
    skin_contact=np.zeros_like(L)
    # The band below B in the 690 floats over a bright triangle. Follow the
    # actual lower edge, not the top of the control's footbed.
    for coords,span,amp,w in [
        ([(1098,308),(1117,310),(1141,318),(1158,326),(1176,340)],(1098,1176),22,3.8),
        ([(1246,325),(1260,324),(1271,318),(1284,313)],(1246,1284),15,3.4)]:
        z1=Y-line(coords); env=pulse(X,*span,7)
        skin_contact-=amp*env*G(z1-1.6,w)*S((z1+.0)/1.3)*(1-.60*S((z1-2)/4.5))
    receiver=(~blocked)&(shelf<.10)&(wall<.1)&(Y<top-4)
    return (rub+texture+receiver*skin_contact),receiver&(skin_contact<-.35)
def seated_parts(arr):
    # Compare wider crop: in the reference the last section of B opens toward
    # its seat before touching the platform. This section was missing, so
    # darkening the old edge alone could only repeat the same failure.
    q=arr.copy()
    def poly(pts,sigma=.58):
        m=Image.new('L',base.size)
        ImageDraw.Draw(m).polygon([(x-876,y-175) for x,y in pts],fill=255)
        return gaussian_filter(np.asarray(m,dtype=float)/255,sigma)
    Btip=poly([(1156,317),(1166,319),(1178,324),(1187,330),(1200,338),(1200,342),
               (1190,348),(1176,351),(1170,344),(1167,336),(1159,329)])
    Dtip=poly([(1277,296),(1281,299),(1281,311),(1276,319),(1270,323),
               (1257,329),(1251,329),(1252,325),(1262,320),(1269,307)])
    Bguard=(X>=1156)&(X<=1202)&(Y>=316)&(Y<=352)
    Dguard=(X>=1250)&(X<=1282)&(Y>=296)&(Y<=330)
    Btip*=Bguard
    Dtip*=Dguard
    constraints=(Bguard|Dguard)&(g['C']<.1)&(g['A']<.1)&(v<.80)
    support=np.maximum(Btip,Dtip)*constraints
    # Blend back into the existing faces; force two narrow occlusions to sit
    # at their receiving surface, not a continuous black perimeter.
    bseat=line([(1155,327),(1165,337),(1175,350),(1188,347),(1202,340)])
    dseat=line([(1250,328),(1260,327),(1270,322),(1282,313)])
    db=Y-bseat; dz=Y-dseat
    tone=(155+7*long+4.4*knots+2.6*paper-19*np.maximum(G(db+1,2.4)*Bguard,G(dz+1,1.8)*Dguard)
          +12*np.maximum(G(db+6.1,2.6)*Bguard,G(dz+4.7,2.1)*Dguard))
    contact=8*support*(np.maximum(G(db-1.2,1.3)*Bguard,G(dz-1.1,1.3)*Dguard))
    q=q+.86*support[...,None]*(tone[...,None]+sepia-q)-contact[...,None]
    return q,constraints
def build(mode):
    target,alpha=sole(mode)
    next_rgb=a+alpha[...,None]*(target[...,None]+sepia-a)
    for k,(shade,mask) in leather.items():
        factor=.88 if mode=='continuous' else .79
        next_rgb=next_rgb+factor*mask[...,None]*(shade[...,None]+sepia-a)
    # A and B have an immediate receiver on the visible planted surface.
    # Texture stays separate from a contact shadow confined to the receiver.
    tone=np.zeros_like(L)
    for x,y,sx,sy,amp in [(1061,377,13,2.1,12),(1104,365,7,2.2,11),(1179,343,11,2.1,15),(1258,327,11,1.8,15)]:
        tone-=amp*G(X-x,sx)*G(Y-y,sy)
    next_rgb+=tone[...,None]*((shelf>.18)&~blocked)[...,None]
    skin=np.zeros_like(blocked)
    if mode in ('dry','seat'):
        dd,skin=dry_cues()
        allowed=(keep&~blocked)|((g['A']>0)|(g['B']>0)|(g['D']>0))|skin
        next_rgb+=np.where(allowed,dd*(.78 if mode=='seat' else 1),0)[...,None]
        if mode=='seat':
            next_rgb,newseat=seated_parts(next_rgb)
            skin=skin|newseat
    q=np.uint8(np.rint(np.clip(next_rgb,0,255))); d=np.any(q!=a,axis=-1)
    domain=skin|keep|((shelf>.18)&~blocked)|(g['A']>0)|(g['B']>0)|(g['D']>0)
    assert not np.any(d&~domain)
    assert not np.any(d&(g['C']>.19))
    print(mode,d.sum(),(d&(wall>.3)).sum(),(d&(shelf>.3)).sum(),
          *(int((d&(g[k]>.26)).sum()) for k in leather),
          *(round(float(np.median(q[m]@W)),2) for m in ((wall>.3)&~blocked,(shelf>.3)&~blocked,*[g[k]>.26 for k in leather])))
    return Image.fromarray(q), d
study1, _ = build('panels')
study2,de=build('continuous')
study3,_=build('dry')
study4,de=build('seat')
assert study1.tobytes()!=study2.tobytes()
study4.save(out/'PIE_RECONSTRUCCION_INTEGRADA_ESTUDIO.png',optimize=True)
red=np.array(base);red[de]=[232,29,44];red=Image.fromarray(red)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def crop(im,b):return im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(b)))
def paste(panel,im,label,x,y,w,h):
    ImageDraw.Draw(panel).text((x+4,y),label,font=f,fill='#38291f')
    z=im.copy();z.thumbnail((w,h),Image.Resampling.LANCZOS)
    if z.width<w*.75: z=z.resize((min(w,z.width*2),min(h,z.height*2)),Image.Resampling.NEAREST)
    panel.paste(z,(x+4,y+22))
P='PIE_RECONSTRUCCION_INTEGRADA_'
panel=Image.new('RGB',(960,630),'#f4ede3')
for i,(label,im) in enumerate([('Original',ref),('690 · Control',base),('871 · Zonas enlazadas',study1),
 ('872 · Planta continua',study2),('873 · Grafito y asiento',study3),('874 · Asiento dibujado',study4),('874 / Original · 50 %',Image.blend(study4,ref,.5)),('874 · Rojo / Red vs 690',red)]):
    x,y=i%3*320,i//3*315
    paste(panel,im,label,x,y,310,193)
    paste(panel,crop(im,(904,357,1286,432)),'Punta, empeine y talón / Toe to heel',x,y+215,310,75)
panel.save(out/(P+'COTEJO.jpg'),quality=92,optimize=True)
panel=Image.new('RGB',(1040,480),'#f4ede3')
for row,(tag,box) in enumerate([('Punta + base de A / Toe + A seat',(934,358,1098,430)),
 ('Apoyo B + canto / B seat and edge',(1101,313,1202,386)),('Talón / Heel',(1205,287,1297,358))]):
    ImageDraw.Draw(panel).text((4,row*160+2),tag,font=f,fill='#38291f')
    for j,(label,im) in enumerate([('Original',ref),('690',base),('874',study4),('Rojo / Red vs 690',red)]):
        paste(panel,crop(im,box),label,j*260,row*160+25,250,109)
panel.save(out/(P+'MICRORRECORTES.png'),optimize=True)
