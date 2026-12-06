"""Desplazamiento local de dibujos con exposiciones A, aplicado a un solo gesto."""
import json,sys,subprocess
from pathlib import Path
import numpy as np
from scipy.ndimage import map_coordinates
from PIL import Image,ImageOps,ImageDraw,ImageFilter
from scipy.interpolate import PchipInterpolator
src,n,poses,dest=sys.argv[1:]; n=int(n)
W,H=432,768
plate=ImageOps.fit(Image.open(src).convert('RGB'),(W,H),Image.Resampling.LANCZOS)
shot=Path(src).stem
# Matte cut separately from the cloth. The movement belongs to the stone,
# not the textile immediately behind it. Coordinates are for the 432×768 plate.
cel_defs={
 'rueda-la-primera': ([(98,220),(101,195),(115,171),(133,152),(149,146),(160,152),(167,168),(163,197),(150,213),(141,228),(121,238),(108,240)],(132,193), (66,-2),26,14,-53),
 'sale-boca-abajo': ([(147,568),(149,531),(167,485),(173,466),(176,452),(193,441),(228,431),(252,430),(263,439),(263,448),(286,448),(308,457),(330,474),(346,495),(350,509),(343,527),(330,548),(315,569),(289,593),(265,606),(244,611),(218,606),(194,600),(165,595),(151,583)],(248,521),(-34,140),11,9,20),
 'piedra-se-mueve-cuenco-no': ([(350,421),(354,410),(372,399),(394,392),(413,393),(424,403),(427,414),(420,427),(404,437),(380,439),(362,435),(353,432)], (389,416),(-33,-45),9,12,-38),
}
cel=None
if shot in cel_defs:
 points,(ox,oy),(dx0,dy0),dx,dy,degrees=cel_defs[shot]
 bx0=min(z[0] for z in points)-3;bx1=max(z[0] for z in points)+4
 by0=min(z[1] for z in points)-3;by1=max(z[1] for z in points)+4
 # Donor is a neighbour of the same original, aligned with the weave.
 bounds=(bx0,by0,bx1,by1);w0,h0=bx1-bx0,by1-by0
 matte=Image.new('L',(w0,h0))
 ImageDraw.Draw(matte).polygon([(x-bx0,y-by0) for x,y in points],fill=255)
 matte=matte.filter(ImageFilter.GaussianBlur(1.05))
 sprite=plate.crop(bounds).convert('RGBA');sprite.putalpha(matte)
 clean=plate.crop((bx0+dx0,by0+dy0,bx1+dx0,by1+dy0))
 plate.paste(clean,(bx0,by0),matte.filter(ImageFilter.GaussianBlur(2.4)))
 cel=sprite,(ox,oy),dx,dy,degrees
im=np.asarray(plate)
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
 'rodar':[0,0,.06,.24,.70,.94,1,1],
 'volcar':[0,0,.02,.28,.69,1,1,1],
 'tensa':[0,0,.17,.73,1,1,1,1],
 'asento':[0,.10,.47,.86,1,1,1,1],
 'apoya':[0,.18,.72,1,.92,.89,.89,.89],
}
for cx,cy,sx,sy,dx,dy,m in spec:
 if cel and m in ('rodar','volcar'):continue
 z=np.exp(-1.6*((x/W-cx)/sx)**2-1.6*((y/H-cy)/sy)**2).astype('float32')
 np.clip((z-.10)/.9,0,1,out=z)
 f=PchipInterpolator([0,.12,.24,.39,.51,.60,.77,1],KEYS[m])
 axes.append((z,cx*W,cy*H,dx,dy,f,m))
winkel={'rodar':59.0,'volcar':101.0,'asento':7.0}
p=subprocess.Popen(['ffmpeg','-hide_banner','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','pipe:0','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','veryfast','-threads','2','-crf','16','-pix_fmt','yuv420p',dest],stdin=subprocess.PIPE)
i=0
roll=PchipInterpolator([0,.14,.23,.36,.53,.73,1],[0,0,.06,.22,.74,1,1])
while i<n:
 v=i/max(1,n-1)
 xx=x.copy();yy=y.copy()
 for mask,px,py,dx,dy,f,m in axes:
  a=float(f(v))
  if m in winkel:
   # The rigid inner region turns around the stone/bowl centre. Nothing
   # shifts outside its matte; the paper and the olive hillside stay pinned.
   hard=np.clip(mask*2.35,0,1)
   phase=np.float32(a*winkel[m]*np.pi/180)*hard
   cc=np.cos(phase);ss=np.sin(phase)
   z0=x-px-dx*a*hard;w0=y-py-dy*a*hard
   xx+=px+cc*z0+ss*w0-x;yy+=py-ss*z0+cc*w0-y
  else:
   xx-=dx*a*mask;yy-=dy*a*mask
 current=im
 frame=np.stack([map_coordinates(current[:,:,k],[yy,xx],order=1,mode="nearest") for k in range(3)],axis=-1)
 if cel:
  sprite,(ox,oy),dx,dy,degrees=cel
  a=float(roll(v))
  art=sprite.rotate(degrees*a,resample=Image.Resampling.BICUBIC,expand=True)
  where=(round(ox+dx*a-art.width/2),round(oy+dy*a-art.height/2))
  f=Image.fromarray(frame);f.paste(art,where,art);frame=np.asarray(f)
 data=frame.tobytes()
 hold=min(2 if .24 < v < .61 and (cel or any(o[-1] in ('toca','paso','suelta','alza','tira','borra','apoya','rodar','volcar','tensa','asento') for o in axes)) else 3,n-i)
 for _ in range(hold):p.stdin.write(data)
 i+=hold
p.stdin.close()
if p.wait():raise SystemExit(p.returncode)
