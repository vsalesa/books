"""Paint distinct value planes for both seams of A and B's seat on 690."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator

def source(script,mat,original):
 old=sys.argv
 try:
    sys.argv=list(map(str,[script,mat,original]));s=Path(script).read_text();g={}
    exec(compile(s[:s.index('\nbest=int')],str(script),'exec'),g)
    return g
 finally:sys.argv=old

def main():
 h=source(*sys.argv[1:4]);base,ref=h['base'],h['ref']
 A=(h['A']>0);B=(h['B']>0)&~A
 rgb=np.asarray(base,dtype=float); Y,X=np.indices(A.shape,dtype=float);X+=876;Y+=175
 def G(d,s):return np.exp(-.5*(d/s)**2)
 def taper(t,a,b,w):
    v=np.clip(np.minimum((t-a)/w,(b-t)/w),0,1)
    return v*v*(3-2*v)
 def path(v,uv):
    v0,w=zip(*uv)
    return PchipInterpolator(v0,w)(np.clip(v,v0[0],v0[-1]))
 # First arch rolls under the near-left edge; the other seam travels
 # down the opposite side of the instep and is partly lost in light.
 yl=path(X,[(923,320),(939,310),(958,301),(976,296),(995,293),(1014,292),(1032,295),(1049,300)])
 wa=taper(X,923,1050,12)*(.86+.14*np.sin(X*.16+1.4))
 dl=yl-Y
 left=wa*(-35*G(dl,3.8)+15*G(dl-6.4,1.9)-8*G(dl-11,4.7))
 neg=path(Y,[(265,1017),(278,1036),(292,1053),(308,1066),(325,1074),(343,1083),(360,1091),(378,1098)])
 pos=path(Y,[(263,1048),(276,1061),(290,1078),(306,1088),(325,1099),(342,1109),(359,1116),(374,1126)])
 t=taper(Y,265,379,11)
 # Position of highlight and shadow separate: not two traced lines.
 # The brightest mark dies out at the bend, returns briefly with a
 # different width at the facing surface, and loses the far seam.
 near=X-neg; far=pos-X
 v1=path(Y,[(265,.42),(278,1),(291,.45),(302,.91),(316,.28),(335,.75),(356,.51),(377,.23)])
 v2=path(Y,[(265,.15),(278,.45),(290,.73),(305,.22),(321,.60),(341,.38),(358,.16),(377,.05)])
 sides=t*(-23*G(near-1,2.7)*v1+19*G(near-6.7,2.2)*v1-18*G(far-1,3.0)*v2+9*G(far-5.0,2.7)*v2)
 mid=np.clip((X-neg)/np.maximum(pos-neg,3),0,1)
 # Long plane shapes follow each bend, without whitening the entire face.
 face=t*(-16*G(mid-.70-.12*np.sin((Y-270)*.073),.22)+8*G(mid-.33,.26)-6*G(Y-306,10))
 # B contact sits underneath the near face, darkens under the occlusion,
 # and fades before the far taper. No painting outside the leather.
 bl=path(X,[(1083,301),(1095,308),(1112,309),(1127,313),(1142,317),(1157,325),(1175,336),(1184,340)])
 broll=taper(X,1081,1185,9)*(-17*G(bl-Y-1,2.8)+11*G(bl-Y-8.5,4.7)) -24*G(X-1093,9)*G(Y-296,13)
 rng=np.random.default_rng(842)
 irregular=1+np.clip(gaussian_filter(rng.normal(size=A.shape),.75)*.22,-.30,.30)
 dlst=[]
 for n,(w1,w2,w3,w4) in {839:(1,0,0,0),840:(0,1,0,0),841:(0,0,1,0),842:(0,0,0,1),843:(1,1,1,1),844:(1,.66,1,.75)}.items():
    val=(A*(w1*left+w2*sides+w3*face)+B*w4*broll)*irregular
    out=np.uint8(np.rint(np.clip(rgb+val[...,None]*np.array([.97,1.,1.02]),0,255)))
    changed=np.any(out!=rgb,axis=-1);assert not np.any(changed&~(A|B))
    print(n,int(changed.sum()),int((changed&A).sum()),int((changed&B).sum()),
          round(float(np.median(out[A]@[.213,.715,.072])),2),round(float(np.median(out[B]@[.213,.715,.072])),2))
    dlst.append((str(n),Image.fromarray(out)))
 best=dlst[-2][1];best.save('PIE_CANALES_AB_ESTUDIO.png',optimize=True)
 assert len({i.tobytes() for _,i in dlst})==6
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
 crop=lambda im,box:im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(box)))
 obs=(920,260,1164,344)
 grid=Image.new('RGB',(960,943),'#f4ede3')
 items=[('Original',ref),('690',base)]+dlst+[('843 / Original · 50 %',Image.blend(best,ref,.5))]
 for j,(label,im) in enumerate(items):
    x,y=j%3*320,j//3*312
    ImageDraw.Draw(grid).text((x+4,y+6),label,fill='#38291f',font=font)
    grid.paste(im.resize((311,186),Image.Resampling.LANCZOS),(x+4,y+27))
    grid.paste(crop(im,obs).resize((305,105),Image.Resampling.NEAREST),(x+4,y+213))
 grid.save('PIE_CANALES_AB_COTEJO.jpg',quality=90,optimize=True)
 red=np.asarray(base).copy();red[np.any(red!=np.asarray(best),axis=-1)]=[232,28,47]
 panels=[('A: arco / arch',(924,272,1045,330)),('A: cantos / edges',(1023,275,1115,365)),('B: asiento / seat',(1086,279,1172,332))]
 panel=Image.new('RGB',(1120,525),'#f4ede3')
 for row,(tag,box) in enumerate(panels):
    ImageDraw.Draw(panel).text((5,row*175+4),tag,fill='#38291f',font=font)
    for j,(label,im) in enumerate([('Original',ref),('690',base),('843',best),('Rojo / Red vs 690',Image.fromarray(red))]):
        ImageDraw.Draw(panel).text((j*280+5,row*175+26),label,fill='#38291f',font=font)
        q=crop(im,box)
        panel.paste(q.resize((q.width*2,q.height*2),Image.Resampling.NEAREST) if q.height<=62 else q.resize((q.width*3//2,q.height*3//2),Image.Resampling.NEAREST),(j*280,row*175+44))
 panel.save('PIE_CANALES_AB_MICRORRECORTES.png',optimize=True)

if __name__=='__main__':main()
