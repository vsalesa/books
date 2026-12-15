"""Heel support study. Reference provides observations only, never paint pixels."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import PchipInterpolator
base_path,source,out=map(Path,sys.argv[1:4]); out.mkdir(parents=True,exist_ok=True)
base=Image.open(base_path).convert('RGB'); a=np.asarray(base,float)
raw=np.asarray(Image.open(source).convert('RGB'))
y,x=np.indices((259,434),dtype=float)
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],axis=-1)
X,Y=x+876,y+175; W=np.array([.213,.715,.072]); L=a@W
# Sections are paired by material face and position along the heel, not by
# equal absolute pixel positions. Narrow boxes keep adjacent skin out.
PICKS={
 'D alto':((1270,264,6,6),(1280,264,6,6)),
 'D giro':((1273,298,7,6),(1282,294,6,6)),
 'D bajo':((1263,319,7,5),(1280,313,6,5)),
 'piel limpia':((1255,279,7,9),(1255,279,7,9)),
 'rastro viejo (diagnóstico)':((1254,305,8,7),(1256,309,8,7)),
 'receptor':((1266,332,9,4),(1265,336,9,4)),
 'cana':((1260,334,7,5),(1264,345,7,5)),
 'suelo':((1294,347,8,5),(1293,351,8,5)),
}
def core(rect):
 x,y,w,h=rect
 return (np.abs(X-x)<=w*.5)&(np.abs(Y-y)<=h*.5)
def ask(img,rect):
 q=img[core(rect)]; return np.round(np.quantile(q@W,[.15,.5,.85]),1),round(float(np.median(q[:,0]-q[:,2])),1)
for n,(b,r) in PICKS.items():print(n,ask(a,b),ask(ref,r))
if len(sys.argv)>4 and sys.argv[4]=='--measure':
 region=(1193,240,1305,359)
 for i,im in enumerate([Image.fromarray(np.uint8(ref)),base]):
   im=im.crop((region[0]-876,region[1]-175,region[2]-876,region[3]-175)).resize((672,714))
   d=ImageDraw.Draw(im)
   def Xc(x):return (x-region[0])*6
   def Yc(y):return (y-region[1])*6
   for xx in range(1195,1305,5):d.text((Xc(xx)+1,2),str(xx),fill='red');d.line([(Xc(xx),15),(Xc(xx),714)],fill='#aa8380',width=1)
   for yy in range(245,359,5):d.text((0,Yc(yy)),str(yy),fill='red');d.line([(24,Yc(yy)),(672,Yc(yy))],fill='#aa8380',width=1)
   im.save(out/f'grid{i}.png')
 raise SystemExit
def S(z):
 z=np.clip(z,0,1);return z*z*(3-2*z)
def G(z,s):return np.exp(-.5*(z/s)**2)
def shape(pts,w=.54):
 m=Image.new('L',base.size);ImageDraw.Draw(m).polygon([(p-876,q-175) for p,q in pts],fill=255)
 return gaussian_filter(np.asarray(m,float)/255,w)
def cross(points,g):
 u,v=map(np.asarray,zip(*points));return PchipInterpolator(u,v)(np.clip(g,u[0],u[-1]))
rng=np.random.default_rng(900)
def noise(s):
 n=gaussian_filter(rng.normal(size=L.shape),s)
 return n/n.std()
fine=noise(.42);tooth=noise((.76,1.3));mottle=noise((2.3,1.5))
hif=np.clip(L-gaussian_filter(L,.90),-9,9)
sepia=np.array([6.7,-1.34,-7.2])
# Existing 889 actual outer edge, not the further-right source outline.
INNER=[(257,1267),(270,1270),(284,1273),(297,1273),(308,1269),(319,1261),(327,1255)]
OUTER=[(257,1274),(270,1279),(284,1283),(297,1286),(308,1287),(319,1275),(327,1260)]
BODY=[(1264,255),(1274,256),(1279,270),(1283,283),(1287,302),(1287,312),
 (1280,321),(1270,327),(1256,331),(1253,326),(1264,313),(1272,299),(1274,287),(1270,273)]
# Legacy blotch under and left of the current band is skin in the wider
# observation. Select only old marks, not the clean heel, knot or trailing loop.
STRAY=[(1258,289),(1268,283),(1273,292),(1279,305),(1270,318),(1257,327),
 (1243,328),(1235,323),(1240,316),(1247,306)]
SUPPORT=[(1221,333),(1240,325),(1257,325),(1277,315),(1288,311),(1288,318),
 (1268,332),(1256,338),(1230,348),(1222,346)]
LEDGE=[(1223,342),(1240,334),(1259,327),(1276,321),(1287,317),(1281,324),
 (1266,333),(1246,341),(1225,350)]
qbody=shape(BODY,.66)
old=shape(STRAY,1.2)
seat=shape(SUPPORT,.86);ledge=shape(LEDGE,1.1)
guard=(X>=1220)&(X<=1289)&(Y>=254)&(Y<=350) 
def build(n, width, bodyStrength, footStrength, stitchStrength):
    i=cross(INNER,Y)+width*G(Y-296,19)
    j=cross(OUTER,Y)
    u=np.clip((X-i)/np.maximum(j-i,1),0,1)
    leather=qbody*S((X-i+.9)/2)*guard
    if n==901:
        # The lower receiver is light in the source; the dark region belongs
        # on the upright face and on a short contact just under its end.
        old_tail=shape([(1232,313),(1239,305),(1248,298),(1257,299),(1264,305),
                        (1263,313),(1252,322),(1242,325),(1236,324)],1.05)
    else:
        old_tail=np.zeros_like(L)
    under=np.maximum(old,old_tail)*(1-leather)*guard
    # Retain clean skin high frequencies from the control while reconstructing
    # mean value only over the old misplaced heel shadow.
    skin=191+9*G(X-1247,14)*G(Y-299,19)-19*G(Y-(327-.20*(X-1255)),4.80)
    skin+=4.0*mottle+2.55*tooth+.29*hif
    paint=a+(under*bodyStrength)[...,None]*(skin[...,None]+sepia-a)
    # D's highlights break by bend. The upper leather sample is not washed
    # out, so the stronger drop falls at the middle and underside only.
    face=151+12*G(Y-264,15)+12*G(u-.40,.16)-26*G(u-.11,.14)
    face+=-13*G(Y-297,12)-16*G(Y-318,7.2)+10*G(u-.81,.08)*(.7+.3*mottle)
    face+=3.5*mottle+3.1*tooth+1.9*fine
    wear=7.8*G(u-(.34+.09*np.sin(Y*.24)),.12)*(.33+.67*G(np.sin((Y-1.6*X)*.27),.53))
    stitches=np.zeros_like(L)
    for yy,v,w in [(268,.21,1.1),(274,.23,1),(282,.70,.9),(290,.73,.85),(297,.26,1),
                   (306,.25,1.1),(312,.70,1.0),(318,.45,.8),(323,.67,.95)]:
        stitches+=w*(17*G(Y-yy+.40,.74)*G(u-v-.07*(Y-yy),.095)
                     -22*G(Y-yy+1,.63)*G(u-v+.08,.075))
    paint+=(leather*bodyStrength)[...,None]*((face+wear+stitches*stitchStrength)[...,None]+sepia-paint)
    # Receiving surface and lower side share the same break in direction, but
    # not the same dark wash. Vary bundles as short runs rejoining the long lip.
    crest=cross([(1222,343),(1240,334),(1258,330),(1275,322),(1288,316)],X)
    z=Y-crest; order=S((z+.60)/4.2)
    bed=171+5*tooth+4.4*mottle+1.1*fine-15*G(z+3.3,1.3)*G(X-1258,13.7)
    cane=147+5*tooth+3.9*fine+6*mottle
    for cx,cw,yy,sl,gain in [(1230,15,4,.065,8),(1248,12,5,.03,10),(1261,12,2,-.12,15),(1275,10,3,-.08,11),(1283,8,2,.07,9)]:
        over=(z-yy)-(X-cx)*sl
        cane+=gain*G(X-cx,cw)*(G(over,.72)-.83*G(over-1.6,.93))
    lash=np.zeros_like(L)
    for xx in [1239,1246,1252,1262,1268,1277,1282]:
        lash+=19*G(X-xx-.42*z,.66)*G(z-1.0,1.55)-16*G(X-xx+.5,.6)*G(z+1.55,.61)
    if n==901:
        order=S((z-1.6)/4.6)
        bed+=9*G(z+.9,2.4)-9.8*G(z+3.1,.64)*G(X-1261,9.5)
        cane-=4.2*S((z-2.8)/4.5)
    target=bed*(1-order)+cane*order+lash*stitchStrength
    receiving=(seat*(1-leather) + .32*ledge*order*(1-leather))*.79*guard
    paint+=footStrength*receiving[...,None]*(target[...,None]+sepia-paint)
    res=np.uint8(np.rint(np.clip(paint,0,255))); d=np.any(res!=a,axis=-1)
    assert not np.any(d&~guard)
    print(n,int(d.sum()),int((d&(leather>.33)).sum()),int((d&(receiving>.28)).sum()),{k:ask(res,b) for k,(b,r) in PICKS.items()})
    return Image.fromarray(res),d
versions=[(n,*build(n,w,b,s,c)) for n,w,b,s,c in [(897,-1.,.75,.65,.7),(898,.60,.82,.83,.86),(899,.95,.93,.91,1.),(900,1.28,.97,1.0,1.1),(901,.32,.96,.98,1.13)]]
assert len({im.tobytes() for _,im,_ in versions})==len(versions)
name,chosen,d=versions[-1];P='PIE_TALON_CARAS_HOMOLOGAS_'
chosen.save(out/(P+'ESTUDIO.png'),optimize=True)
red=np.asarray(base).copy();red[d]=[228,30,44]; red=Image.fromarray(red)
ori=Image.fromarray(np.uint8(ref))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def crop(im,b):return im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(b)))
def paste(panel,im,label,x,y,w,h,near=False):
 ImageDraw.Draw(panel).text((x+4,y),str(label),font=f,fill='#38291f')
 rt=min(w/im.width,h/im.height)
 pic=im.resize((round(im.width*rt),round(im.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.LANCZOS)
 panel.paste(pic,(x+4,y+22))
plate=Image.new('RGB',(960,885),'#f4ede3')
for i,(k,im) in enumerate([('Original',ori),('889',base)]+[(tag,z) for tag,z,_ in versions]+[(str(name)+' / Original · 50 %',Image.blend(chosen,ori,.5)),('Rojo / Red vs 889',red)]):
 xx,yy=i%3*320,i//3*295
 paste(plate,im,k,xx,yy,310,186)
 paste(plate,crop(im,(1222,263,1294,353)),'Talón y receptor / Heel and seat',xx,yy+212,310,66,True)
plate.save(out/(P+'COTEJO.jpg'),quality=92,optimize=True)
panel=Image.new('RGB',(1040,376),'#f4ede3')
for i,(k,b) in enumerate([('Vuelta de D / D turn',(1243,251,1293,331)),('Plantilla y canto / Footbed and sidewall',(1219,309,1293,354))]):
 ImageDraw.Draw(panel).text((4,i*184+3),k,font=f,fill='#38291f')
 for j,(tag,im) in enumerate([('Original',ori),('889',base),(str(name),chosen),('Rojo / Red vs 889',red)]):
  paste(panel,crop(im,b),tag,j*260,i*184+25,250,124,True)
panel.save(out/(P+'MICRORRECORTES.png'),optimize=True)
diag=Image.new('RGB',(800,496),'#f4ede3')
for i,im in enumerate([ori,base]):
 x0=i*400
 z=crop(im,(1219,246,1303,357)).resize((336,444),Image.Resampling.NEAREST); dd=ImageDraw.Draw(z)
 for j,(k,v) in enumerate(PICKS.items()):
  x,y,w,h=v[1 if i==0 else 0]; c=['#366462','#406fa7','#29537e','#469942','#bc3d41','#ba773a','#6a6d69','#9b6cb2'][j]
  dd.rectangle(((x-w/2-1219)*4,(y-h/2-246)*4,(x+w/2-1219)*4,(y+h/2-246)*4),outline=c,width=3)
  dd.text(((x-1219)*4-22,(y-246)*4-18),str(j+1),fill=c,font=f)
 paste(diag,z,'Original' if not i else '889 · Control',x0+10,5,390,444)
 dd=ImageDraw.Draw(diag);dd.text((x0+10,461),'1–3 cuero · 4 piel · 5 rastro · 6–8 receptor/canto/suelo',font=f,fill='#38291f')
diag.save(out/(P+'SECCIONES.png'),optimize=True)
