"""Desplazamiento local de dibujos con exposiciones A, aplicado a un solo gesto."""
import json,sys,subprocess
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image,ImageOps
from scipy.interpolate import PchipInterpolator
src,n,poses,dest=sys.argv[1:]; n=int(n)
W,H=432,768
im=np.asarray(ImageOps.fit(Image.open(src).convert('RGB'),(W,H),Image.Resampling.LANCZOS))
y,x=np.indices((H,W),dtype='float32')
axes=[]
spec=json.loads(Path(poses).read_text())[Path(src).stem]
KEYS={
 'aire':[0,.2,.77,.31,-.34,-.16,.19,.38],
 'toca':[0,0,.25,1,.91,.35,.32,.32],
 'alza':[0,-.07,.31,.89,1,.83,.80,.80],
 'mira':[0,.05,.22,.71,.83,.54,.51,.51],
 'tira':[0,.08,-.14,.20,.94,.85,.82,.82],
 'paso':[0,-.04,-.29,.34,1,.81,.82,.82],
 'suelta':[0,-.12,.08,.53,1,1,1,1],
 'borra':[0,-.16,.31,.95,.75,.49,.16,.10],
 'apoya':[0,.18,.72,1,.92,.89,.89,.89],
}
for cx,cy,sx,sy,dx,dy,m in spec:
 z=np.exp(-1.6*((x/W-cx)/sx)**2-1.6*((y/H-cy)/sy)**2).astype('float32')
 np.clip((z-.10)/.9,0,1,out=z)
 f=PchipInterpolator([0,.12,.24,.39,.51,.60,.77,1],KEYS[m])
 axes.append((z,dx,dy,f,m))
p=subprocess.Popen(['ffmpeg','-hide_banner','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','pipe:0','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','veryfast','-threads','2','-crf','16','-pix_fmt','yuv420p',dest],stdin=subprocess.PIPE)
i=0
while i<n:
 v=i/max(1,n-1)
 xx=x.copy();yy=y.copy()
 for mask,dx,dy,f,m in axes:
  a=float(f(v));xx-=dx*a*mask;yy-=dy*a*mask
 current=im
 if Path(src).stem=='borra-carbon':
  # Fija el codo y el fondo. Al frotar, parte del grafito se borra;
  # conserva el extremo de la raya, que reaparece en el siguiente plano.
  ang=-.46
  px=x-W*.646;py=y-H*.513
  a=px*np.cos(ang)+py*np.sin(ang)
  b=-px*np.sin(ang)+py*np.cos(ang)
  mark=np.clip((np.exp(-.6*(a/21)**2-1.6*(b/9)**2)-.12)/.88,0,1)
  t=float(np.clip((v-.30)/.26,0,1)); gate=t*t*(3-2*t)
  clean=np.roll(im,13,axis=0)
  alpha=(mark*gate*.78)[...,None]
  current=np.uint8(np.clip(im*(1-alpha)+clean*alpha,0,255))
 data=np.stack([map_coordinates(current[:,:,k],[yy,xx],order=1,mode="nearest") for k in range(3)],axis=-1).tobytes()
 hold=min(2 if .24 < v < .61 and any(o[-1] in ('toca','paso','suelta','alza','tira','borra','apoya') for o in axes) else 3,n-i)
 for _ in range(hold):p.stdin.write(data)
 i+=hold
p.stdin.close()
if p.wait():raise SystemExit(p.returncode)
