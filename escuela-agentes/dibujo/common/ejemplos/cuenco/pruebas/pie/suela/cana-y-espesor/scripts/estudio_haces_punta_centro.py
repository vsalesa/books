"""Model overlapping cane banks in the toe and middle of the sole."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter

def source(script,mat,original):
 old=sys.argv
 try:
    sys.argv=list(map(str,[script,mat,original]));s=Path(script).read_text();g={}
    exec(compile(s[:s.index('\nbest=int')],str(script),'exec'),g)
    return g
 finally:sys.argv=old

# Each tuple gives the hand-selected horizontal extent, upper-wall height,
# change of direction through the group, width and strength. No repeated grid.
TOE=[(904,928,.39,.27,.12,18),(920,948,.57,.21,.17,14),
     (946,970,.29,.12,.12,18),(959,983,.58,-.06,.17,16),
     (979,998,.32,-.13,.14,13),(991,1017,.56,-.18,.15,18)]
MID=[(1023,1050,.38,-.16,.14,17),(1043,1063,.63,-.23,.15,14),
     (1054,1082,.33,-.21,.12,18),(1078,1101,.47,-.27,.16,17),
     (1094,1116,.58,-.21,.14,12),(1108,1132,.25,-.17,.10,18)]

def main():
 h=source(*sys.argv[1:4]);g=h['g'];b,r=h['base'],h['ref']
 a=np.asarray(b,dtype=float); W=np.array([.213,.715,.072]); L=a@W
 x,y,v,wall,shelf,top=[g[key] for key in ('X','Y','v','wall','shelf','top')]
 blocked=np.maximum.reduce([h[k] for k in ('A','B','C','D')])>0
 eligible=(~blocked)&((wall>0)|(shelf>0))
 def G(t,s):return np.exp(-.5*(t/s)**2)
 def taper(t,a,b,w):
    z=np.clip(np.minimum((t-a)/w,(b-t)/w),0,1)
    return z*z*(3-2*z)
 def mass(seq):
    upper=np.zeros_like(L); lower=upper.copy()
    for lo,hi,c,tilt,sz,val in seq:
        f=np.clip((x-lo)/(hi-lo),0,1)
        w=taper(x,lo,hi,(hi-lo)*.25)
        plane=v-c-tilt*(f-.5)-.095*f*(1-f)
        # Light on a sloping upper half; local shadow where a neighbouring
        # bundle passes under it. A new light plane occludes old shadows.
        light=w*val*G(plane+.10,sz*.78)
        shade=w*(val*.73)*G(plane-.09,sz*.57)
        lower=np.maximum(lower,shade*(1-np.clip(light/26,0,.60)))
        upper=np.maximum(upper,light)
    return (upper-lower)*wall
 def crest(lo,hi,centre):
    depth=top-y
    ext=taper(x,lo,hi,10)
    pivot=G(x-centre,(hi-lo)*.27)
    # Keep the platform clear with breaks; avoid shifting its edge into skin.
    return (10*G(depth-1.6,1.7)*(.45+.55*pivot)-9*G(depth-5.0,2.1)*pivot)*shelf*ext
 t=mass(TOE);m=mass(MID);deck=crest(898,1016,951)+crest(1023,1128,1081)
 tone=(wall*G(v-.36,.23)-.66*wall*G(v-.68,.18))*(taper(x,901,1018,12)+taper(x,1023,1129,12))*11
 window=(taper(x,904,1015,9)+taper(x,1024,1131,9))*wall
 # Keep the base's depth but soften only the high-frequency regular repeat
 # under the new banks, not the whole platform, seam or silhouette.
 hf=np.clip(L-gaussian_filter(L,.85),-11,11)*window
 trials=[]
 for n,(s1,s2,s3,s4) in {861:(1,0,.65,0),862:(0,1,.65,0),863:(0,0,1,1),
                          864:(1,1,1,.36),865:(1.39,1.45,1.18,.46)}.items():
    z=s1*t+s2*m+s3*deck+(s4*tone if n==863 else -s4*hf)
    q=np.uint8(np.rint(np.clip(a+z[...,None]*np.array([.99,1.,1.02]),0,255)))
    d=np.any(q!=a,axis=-1);assert not np.any(d&~eligible)
    print(n,int(d.sum()),int((d&(x<1020)).sum()),int((d&(x>=1020)).sum()),
          round(float(np.median(q[wall>.15]@W)),2),round(float(np.median(q[shelf>.4]@W)),2))
    trials.append((str(n),Image.fromarray(q)))
 assert len({m.tobytes() for _,m in trials})==5
 chosen=trials[3][1]
 box=(895,372,1126,432)
 crop=lambda im,box:im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(box)))
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
 grid=Image.new('RGB',(960,885),'#f4ede3')
 for j,(label,im) in enumerate([('Original',r),('690',b)]+trials+[('864 / Original · 50 %',Image.blend(chosen,r,.5))]):
    xx,yy=j%3*320,j//3*295
    ImageDraw.Draw(grid).text((xx+4,yy+4),label,fill='#38291f',font=font)
    grid.paste(im.resize((311,186),Image.Resampling.LANCZOS),(xx+4,yy+24))
    grid.paste(crop(im,box).resize((300,78),Image.Resampling.NEAREST),(xx+4,yy+215))
 grid.save('PIE_SUELA_HACES_EN_GIRO_COTEJO.jpg',quality=90,optimize=True)
 red=np.asarray(b).copy();red[np.any(red!=np.asarray(chosen),axis=-1)]=[232,28,47]
 panel=Image.new('RGB',(984,278),'#f4ede3')
 for row,(tag,box) in enumerate([('Punta / Toe',(898,382,1018,431)),('Centro / Middle',(1018,368,1135,410))]):
    ImageDraw.Draw(panel).text((4,row*144+3),tag,fill='#38291f',font=font)
    for j,(label,im) in enumerate([('Original',r),('690',b),('864',chosen),('Rojo / Red vs 690',Image.fromarray(red))]):
        ImageDraw.Draw(panel).text((j*246+5,row*144+22),label,fill='#38291f',font=font)
        q=crop(im,box)
        panel.paste(q.resize((q.width*2,q.height*2),Image.Resampling.NEAREST),(j*246,row*144+42))
 panel.save('PIE_SUELA_HACES_EN_GIRO_MICRORRECORTES.png',optimize=True)

if __name__=='__main__':main()
