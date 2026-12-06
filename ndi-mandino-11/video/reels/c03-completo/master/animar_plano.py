"""Desplazamiento local de dibujos con exposiciones A, aplicado a un solo gesto."""
import json,sys,subprocess
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image,ImageOps,ImageDraw,ImageFilter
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
 if Path(src).stem=='rueda-casi':
  j=np.clip((x/W-.242)/.072,0,1)
  z*=j*j*(3-2*j)

 f=PchipInterpolator([0,.12,.24,.39,.51,.60,.77,1],KEYS[m])
 axes.append((z,dx,dy,f,m))
rama=None
if Path(src).stem=='suelta-la-rama':
 # Capa recortada del dibujo: arranca de la boca y sale del plano, no vuelve.
 hard=Image.new('L',(W,H))
 polygon=[(.742,.848),(.821,.855),(.895,.873),(.926,.863),(.945,.833),(.962,.842),(.974,.869),(1,.850),(1,.926),(.944,.917),(.910,.894),(.867,.903),(.850,.882),(.807,.878),(.755,.861)]
 ImageDraw.Draw(hard).polygon([(round(a*W),round(b*H)) for a,b in polygon],fill=255)
 matte=hard.filter(ImageFilter.GaussianBlur(1.25)); alpha=np.asarray(matte,dtype='float32')[:,:,None]/255
 clean=np.roll(im,37,axis=0)
 base=np.uint8(np.clip(im*(1-alpha)+clean*alpha,0,255))
 twig=Image.fromarray(im).convert('RGBA');twig.putalpha(matte)
 rama=(base,twig)
p=subprocess.Popen(['ffmpeg','-hide_banner','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','pipe:0','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','veryfast','-threads','2','-crf','16','-pix_fmt','yuv420p',dest],stdin=subprocess.PIPE)
i=0
while i<n:
 v=i/max(1,n-1)
 xx=x.copy();yy=y.copy()
 for mask,dx,dy,f,m in axes:
  a=float(f(v));xx-=dx*a*mask;yy-=dy*a*mask
 current=im
 free=max(0,(v-.31)/.36)
 if rama is not None and free>0: current=rama[0]
 frame=np.stack([map_coordinates(current[:,:,k],[yy,xx],order=1,mode="nearest") for k in range(3)],axis=-1)
 if rama is not None and 0<free<1:
  u=round(14*free); h=round(33*free+94*free*free)
  layer=rama[1].rotate(-21*free,resample=Image.Resampling.BICUBIC,center=(int(W*.756),int(H*.86)),translate=(u,h))
  final=Image.fromarray(frame); final.paste(layer,(0,0),layer);frame=np.asarray(final)
 data=frame.tobytes()
 hold=min(2 if .24 < v < .61 and any(o[-1] in ('toca','paso','suelta','alza','tira','borra','apoya') for o in axes) else 3,n-i)
 for _ in range(hold):p.stdin.write(data)
 i+=hold
p.stdin.close()
if p.wait():raise SystemExit(p.returncode)
