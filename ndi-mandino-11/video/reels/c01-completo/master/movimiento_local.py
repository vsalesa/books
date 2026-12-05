"""Deformación localizada por poses; sin paneos ni ciclos de vídeo.
Recibe dibujo, tipo de movimiento, fotogramas de vídeo. Salida RGB por stdout."""
import sys,math
from PIL import Image,ImageOps
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates
p=sys.argv[1];m=sys.argv[2];n=int(sys.argv[3]);tag=Path(p).stem
S=(720,1280)
im=ImageOps.fit(Image.open(p).convert('RGB'),S,Image.Resampling.LANCZOS)
orig=np.asarray(im)
W,H=im.size
yy,xx=np.mgrid[0:H,0:W].astype('float32');x=xx/W;y=yy/H
# Los controles están en coordenadas normalizadas del dibujo.
# Centro horizontal/vertical, extensión, trayectoria máxima.
PROFILE={
 'head':(.49,.43,.205,.172,9,-7),'hands':(.53,.60,.23,.145,12,-8),
 'object':(.51,.57,.235,.145,4,14),'lift':(.53,.61,.23,.20,-4,-20),
 'walk':(.51,.64,.20,.205,7,8),'cloth':(.48,.60,.185,.21,-9,5),
 'bird':(.46,.64,.145,.143,-12,-12),'air':(.73,.41,.30,.22,6,-3),
 'wind':(.50,.40,.22,.21,14,-4),'water':(.52,.63,.36,.15,9,2),
 'steam':(.51,.57,.122,.16,-2,-7)
}
cx,cy,sw,sh,dx,dy={
 'vela':(.37,.445,.255,.19,19,-9),
 'descarga':(.638,.515,.215,.165,-2,25),
 'horno':(.57,.742,.23,.112,-9,-9),
 'elian-umbral':(.55,.29,.238,.149,-14,8),
 'p04':(.33,.64,.19,.235,-8,-13),
}.get(tag,PROFILE[m])
gauss=lambda a,b,c,d: np.exp(-2*((x-a)/c)**2-2*((y-b)/d)**2)
w=gauss(cx,cy,sw,sh);w=np.where(w>.055,(w-.055)/.945,0)
w2=gauss(cx+.03,cy+.071,sw*.74,sh*.8);w2=np.where(w2>.055,(w2-.055)/.945,0)
ts=np.array([0,.15,.34,.49,.59,.78,.9,1.0])
cfg={
 'head':[0,.09,.63,.88,.88,.59,.47,.47],
 'hands':[0,-.16,.65,.76,.53,.9,.20,.19],
 'object':[0,.14,.53,.88,.93,.92,.89,.89],
 'lift':[0,-.15,.42,.89,.95,.66,.05,.05],
 'walk':[0,.23,.64,.07,.35,.91,.33,.15],
 'cloth':[0,.14,.75,.57,.45,.90,.17,.13],
 'bird':[0,.01,1,.22,.0,.31,.16,.16],
 'air':[0,.09,.43,.86,.68,.94,.44,.49],
 'wind':[0,.21,.56,.92,.61,.32,.52,.33],
 'water':[0,.17,.49,.95,.62,.48,.76,.72],
 'steam':[0,.12,.43,.75,.68,.91,.67,.67]
}
a=PchipInterpolator(ts,cfg[m])
sec=n/24
def frame(t):
 v=float(np.clip(t/max(sec-.041,.1),0,1))
 strength=float(a(v))
 if m=='water':
    fx=w*(dx*.38*np.sin(y*92+t*2.15)+dx*.2*np.sin(t*3.35-x*17))
    fy=w*dy*.8*np.sin(x*28+t*1.6)
 elif m=='wind':
    fx=w*dx*strength*(.5+.5*np.sin(y*18+t*1.37))
    fy=w*dy*strength
 elif m=='walk':
    fx=dx*strength*w+3*(.5-v)*w2
    fy=dy*strength*w-7*float(np.clip(a(min(v+.092,1.0)),0,1))*w2
 else:
    fx=dx*strength*w+dx*.17*max(0,strength)*w2
    fy=dy*strength*w+dy*.11*strength*w2

 def smooth(v):
    c=np.clip(v,0,1);return c*c*(3-2*c)
 if tag=='vela':
    # El casco responde aparte de la tela y permanece junto a su flotación.
    ship=gauss(.37,.608,.32,.067);ship=np.where(ship>.10,(ship-.10)/.90,0)
    water=smooth((y-.564)/.08)*smooth((.76-x)/.11)*smooth((.99-y)/.11)
    fx+=ship*(5.2*strength)+water*2.9*np.sin(y*132+t*1.7)
    fy+=ship*(.7+3.1*strength)+water*.77*np.sin(x*27+t*1.29)
 if tag=='descarga':
    back=gauss(.466,.43,.168,.122);back=np.where(back>.13,(back-.13)/.87,0)
    fx+=back*4.4*strength;fy+=back*8.6*strength
    stop=smooth((.687-y)/.051);fx*=stop;fy*=stop
 if tag=='elian-umbral':
    hands=gauss(.58,.743,.26,.09);hands=np.where(hands>.14,(hands-.14)/.86,0)
    fx+=hands*10*float(np.clip(a(min(v+.095,1.0)),0,1))
    fy+=hands*6*float(np.clip(a(min(v+.095,1.0)),0,1))
    blink=np.exp(-((v-.626)/.039)**2)
    for ex in (.407,.482):
       ey=.29; local=gauss(ex,ey,.035,.021)
       fy+=blink*(ey-y)*H*local*.83
 coords=[np.clip(yy-fy,0,H-1),np.clip(xx-fx,0,W-1)]
 arr=np.stack([map_coordinates(orig[:,:,i],coords,order=1,mode='nearest') for i in range(3)],axis=-1)
 if m=='steam':
    h=(t*.032)%0.18
    vap=gauss(.49+.018*math.sin(t*1.57),(.657 if tag=='horno' else .48)-h,.037+h*.29,.105)
    ramp=(0.50+0.5*math.sin(.76+t*1.07))
    arr=np.uint8(np.clip(arr.astype(np.float32)+(11*vap*ramp)[:,:,None],0,255))
 return arr
out=sys.stdout.buffer
i=0
try:
 while i<n:
  v=i/n
  use=2 if m in ('walk','bird','lift','hands') and .26<v<.48 else 3
  use=min(use,n-i)
  b=frame(i/24).tobytes()
  for _ in range(use):out.write(b)
  i+=use
 out.flush()
except BrokenPipeError:
 # FFmpeg puede cerrar al llegar al límite de salida. El montador coteja el conteo.
 sys.stdout=open('/dev/null','w')
