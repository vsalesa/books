"""Section-led joint study. Register original for diagnostics only, never paint from its pixels."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
recipe, entry, tools, original, study874, study880, output=map(lambda x:Path(x).resolve(),sys.argv[1:])
av=sys.argv
try:
    sys.argv=list(map(str,[recipe,entry,tools,original,study874,output]))
    q={}; exec(compile(recipe.read_text().split('\nvariants=[]')[0],str(recipe),'exec'),q)
finally:sys.argv=av
ref=q['ref']; g=q['h']['g']; previous=Image.open(study880).convert('RGB'); a=np.asarray(previous,float)
rgb874=np.asarray(q['base'],float)
X,Y,top,shelf,wall=[g[k] for k in ('X','Y','top','shelf','wall')]
guard=np.maximum.reduce([q['h'][k] for k in ('A','C')])>.10
W=np.array([.213,.715,.072]); L=a@W
S,G,spl=q['S'],q['G'],q['spl']; s0,s1,s2,paper=[q[k] for k in ('n0','n1','n2','grain')]
sep=q['sep']
bn=np.array([(1092,277,309),(1111,279,309),(1148,286,322),(1172,301,341),(1187,310,347),(1204,332,340)])
# Section readings from a widened view: x1150 and x1180 show widening
# toward the bent zone, not a trailing thin spike; heel must keep contact
# at the upper face of the sole, with the skin/strap boundary protected.
dr=[(1245,327),(1256,326),(1265,323),(1276,315),(1285,308)]
dt=[(1245,333),(1256,332),(1265,330),(1276,323),(1285,316)]
def fns(t):
 return spl(list(zip(bn[:,0],bn[:,t])))
def make_B(strength,seat):
    # Repaint on the older unaltered working substrate, adjusting B's entry
    # and its receiver together. Re-use the brush recipe only, not its mask
    # or the selected 880 pixels on the painted band.
    hu=[(1061,282),(1072,281),(1084,278)]+list(zip(bn[:,0],bn[:,1]))+[(1206,338)]
    lo=[(1061,285),(1072,293),(1084,301)]+list(zip(bn[:,0],bn[:,2]))+[(1206,338)]
    q['hi'],q['lo']=hu[:-1],lo[:-1]
    # The compound brush supplies the broad value model. The useful change
    # here is the narrowed entry and proper section path, not more texture.
    img,_=q['paint']('section',strength,seat,.81)
    fresh=np.asarray(img,float)
    upper=spl(hu); lower=spl(lo); t=np.clip((Y-upper)/np.maximum(lower-upper,1),0,1)
    body=(Y>upper-.25)&(Y<lower+.25)&(X>1085)&(X<1204)
    edit=(X>=1082)&(X<=1210)&(Y>=255)&(Y<=361)&(~guard)&(q['h']['D']<.1)
    broad=S((X-1082)/8)*S((1210-X)/6)*edit
    b=a+(fresh-a)*broad[...,None]
    # Preserve the nonpainted leather and preserve the original warm paper
    # at the crossing. Make sidewall structured before anchoring stitches.
    face=-12*G(t-.82,.099)+8*G(t-.29,.17)*(1+.37*s1)
    face+=6.4*s0+2.6*np.maximum(paper-.40,0) +5*G(t-.10,.042)*(.55+.45*np.cos(X*.19))
    b+=(face*body*edit)[...,None]
    for x in [1105,1116,1124,1136,1147,1159,1171,1183,1190,1197]:
        d=X-x
        thread=(-20*G(d+.6,.63)*G(t-.87,.031)+16*G(d-.80,1.15)*G(t-.84-.10*d,.029))*body*edit
        b+=thread[...,None]
    under=(Y-lower)
    recv=(Y>=lower-1.)&(Y>=top-12)&(~body)&edit
    core=-18*G(under-1.10,1.75)*S((X-1151)/19)*S((1207-X)/8)
    bounced=7*G(under-4.9,1.65)*S((X-1173)/9)*S((1204-X)/7)
    b+=((core+bounced)*recv)[...,None]
    return b,edit
def add_D(b,depth):
    near=S((X-1237)/8)*S((1291-X)/7)
    topcut=spl(dr);bottom=spl(dt); t=(Y-topcut)/np.maximum(bottom-topcut,1)
    # D's turn narrows toward the receiver. Its cast shadow belongs to
    # the footbed, not a continuous black perimeter around the heel.
    lim=(X>=1237)&(X<=1292)&(Y>=289)&(Y<=345)&~guard
    flatten=S((Y-topcut+5)/4)*S((bottom-Y+1.3)/3.2)*near*lim
    ochre=157+8*G(t+.05,.32)-16*G(t-.69,.22)+6*s0+4*s1
    wear=9*G(t-.14,.13)*(0.50+0.50*np.cos(X*.22)) +3.5*np.maximum(paper-.52,0)
    q1=b+depth*flatten[...,None]*(ochre[...,None]+wear[...,None]+sep-b)
    receiver=(shelf>.12)&(wall<.65)&lim
    shadow=(-22*G(Y-bottom-.3,1.70)+7*G(Y-bottom-4.0,1.6))*near*receiver
    # Render the few seen cross stitches: stitch and hole in separate fields.
    stitches=np.zeros_like(L)
    for x,y,z in [(1249,329,1.0),(1254,327,.7),(1262,326,.85),(1269,322,.73),(1277,316,1.0)]:
        dx=X-x;dy=Y-y+.34*dx
        stitches+=z*(20*G(dx-.8,.75)*G(dy-.36*dx,.58)-22*G(dx+1.0,.62)*G(dy+1.1,.66))
    q1+=depth*(shadow+stitches*lim)[...,None]
    return q1,lim
variants=[]
for nm,s,d,dw in [('881',1.8,-1.7,.0),('882',3.3,-.6,.72),('883',2.2,-1.8,.93),('884',4.4,-2.0,1.0)]:
    z,bm=make_B(s,d)
    z,dm=add_D(z,dw)
    y=np.uint8(np.rint(np.clip(z,0,255)));ch=np.any(y!=a,axis=-1)
    assert not np.any(ch&(guard|~(bm|dm)))
    print(nm,int(ch.sum()),int((ch&bm).sum()),int((ch&dm).sum()),int((ch&(wall>.3)).sum()),
          round(float(np.median(y[shelf>.4]@W)),2))
    variants.append((nm,Image.fromarray(y),ch))
assert len({im.tobytes() for _,im,_ in variants})==len(variants)
tag,chosen,ch=variants[-1]
output.mkdir(parents=True,exist_ok=True)
P='PIE_SECCIONES_B_D_'
chosen.save(output/(P+'ESTUDIO.png'),optimize=True)
red=np.asarray(previous).copy();red[ch]=[230,28,44];red=Image.fromarray(red)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def crop(im,b):return im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(b)))
def paste(panel,im,label,x,y,w,h,near=False):
    draw=ImageDraw.Draw(panel);draw.text((x+4,y),label,font=f,fill='#38291f')
    rt=min(w/im.width,h/im.height)
    p=im.resize((round(im.width*rt),round(im.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.LANCZOS)
    panel.paste(p,(x+4,y+22))
plate=Image.new('RGB',(960,885),'#f4ede3')
for i,(label,im) in enumerate([('Original',ref),('880',previous)]+[(tag,z) for tag,z,_ in variants]+[(tag+' / Original · 50 %',Image.blend(chosen,ref,.5)),('Rojo / Red vs 880',red)]):
    x,y=i%3*320,i//3*295
    paste(plate,im,label,x,y,310,186)
    paste(plate,crop(im,(1072,269,1290,374)),'Apoyos B y D / B and D seats',x,y+214,310,58)
plate.save(output/(P+'COTEJO.jpg'),quality=92,optimize=True)
panel=Image.new('RGB',(1040,375),'#f4ede3')
for i,(label,box) in enumerate([('Cruce A/B y plantilla / Crossing and footbed',(1072,266,1216,361)),('D y talón / D and heel',(1236,283,1291,349))]):
    ImageDraw.Draw(panel).text((4,i*184+3),label,font=f,fill='#38291f')
    for j,(k,im) in enumerate([('Original',ref),('880',previous),(tag,chosen),('Rojo / Red vs 880',red)]):
        paste(panel,crop(im,box),k,j*260,i*184+25,250,124,True)
panel.save(output/(P+'MICRORRECORTES.png'),optimize=True)
diag=crop(ref,(1071,259,1292,372)).resize((884,452));drw=ImageDraw.Draw(diag)
def xy(x,y):return ((x-1071)*4,(y-259)*4)
for x,y1,y2 in bn:
    drw.line([xy(x,y1),xy(x,y2)],width=2,fill='#146a8b')
    drw.ellipse((*xy(x-1,y1-1),*xy(x+1,y1+1)),fill='#146a8b')
for (x,y1),(_,y2) in zip(dr,dt):
    drw.line([xy(x,y1),xy(x,y2)],width=2,fill='#b23426')
diag.save(output/(P+'SECCIONES.png'),optimize=True)
