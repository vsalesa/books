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
key=Path(src).stem
# Two shots of the leak: cork and background stay still, a separate inked drop
# grows and physically falls on its own cel (no global warp or looping).
drop_specs={
 'gota-bajo-rama': ((138,474,159,533),(142,500,157,530), (148,479),.57,190,20),
 'tapon-inclinado': ((153,482,216,567),(156,479,214,565), (185,485),.21,132,64),
}
drop=None
if key in drop_specs:
 clear,bx,origin,start,dist,donor_dx=drop_specs[key]
 x0,y0,x1,y1=clear
 donor=plate.crop((x0+donor_dx,y0,x1+donor_dx,y1))
 mask=Image.new('L',(x1-x0,y1-y0))
 ImageDraw.Draw(mask).ellipse((0,-8,mask.width-1,mask.height+2),fill=255)
 sprite=plate.crop(bx).convert('RGBA')
 sm=Image.new('L',sprite.size)
 u,v=sm.size
 ImageDraw.Draw(sm).polygon([(round(u*.44),1),(round(u*.21),round(v*.28)),(1,round(v*.68)),(round(u*.14),round(v*.88)),(round(u*.50),v-1),(round(u*.86),round(v*.88)),(u-2,round(v*.68)),(round(u*.70),round(v*.31)),(round(u*.59),2)],fill=225)
 sprite.putalpha(sm.filter(ImageFilter.GaussianBlur(1.25)))
 plate.paste(donor,(x0,y0),mask.filter(ImageFilter.GaussianBlur(2.2)))
 drop=sprite,origin,start,dist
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
 'palmas':[0,.14,1,.28,.12,.89,.23,.04],
 'gota':[0,.03,.10,.27,.68,.99,1,1],
 'apoya':[0,.18,.72,1,.92,.89,.89,.89],
}
clap = key=='dos-palmadas'
for cx,cy,sx,sy,dx,dy,m in ([] if drop or clap else spec):
 z=np.exp(-1.6*((x/W-cx)/sx)**2-1.6*((y/H-cy)/sy)**2).astype('float32')
 np.clip((z-.10)/.9,0,1,out=z)
 if m=='palmas':
  f=PchipInterpolator([0,.05,.135,.21,.265,.35,.48,1],[0,.12,1,.20,.88,.15,.07,0])
 else:
  f=PchipInterpolator([0,.12,.24,.39,.51,.60,.77,1],KEYS[m])
 axes.append((z,dx,dy,f,m))
if clap:
 # Hand movements close the actual gap instead of moving the whole canvas.
 # At contact the negative space collapses; forearms stay pinned down-screen.
 lf=np.interp(y[:,0], [100,150,230,290,370,480,620], [216,232,218,191,167,122,82])[:,None]
 rf=np.interp(y[:,0], [100,150,230,290,370,480,620], [302,302,279,267,277,309,400])[:,None]
 force=PchipInterpolator([0,.045,.112,.14,.192,.252,.281,.365,.50,1],[0,.24,.89,1,.08,.85,.96,.16,.03,0])
 vertical=np.clip((y-97)/65,0,1)*np.clip((572-y)/215,0,1)
p=subprocess.Popen(['ffmpeg','-hide_banner','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','pipe:0','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','veryfast','-threads','2','-crf','16','-pix_fmt','yuv420p',dest],stdin=subprocess.PIPE)
i=0
while i<n:
 v=i/max(1,n-1)
 xx=x.copy();yy=y.copy()
 for mask,dx,dy,f,m in axes:
  a=float(f(v));xx-=dx*a*mask;yy-=dy*a*mask
 if clap:
  f=float(force(v))*.94*vertical
  mid=(lf+rf)/2;dl=lf+f*(mid-lf);dr=rf+f*(mid-rf)
  xx=np.where(x<dl, x*lf/dl, np.where(x>dr,rf+(x-dr)*(W-1-rf)/(W-1-dr),lf+(x-dl)*(rf-lf)/(dr-dl)))
  xx=xx.astype('float32')
 current=im
 frame=np.stack([map_coordinates(current[:,:,k],[yy,xx],order=1,mode="nearest") for k in range(3)],axis=-1)
 if drop:
  sprite,(ox,oy),start,dist=drop
  grow=(v-start+.20)/.20
  fall=(v-start)/.135
  if grow>0 and fall<1:
   scale=max(.22,min(grow,1.0)); w,h=[max(2,round(n*scale)) for n in sprite.size]
   offset=round(dist*max(fall,0)**2)
   cel=sprite.resize((w,h),Image.Resampling.LANCZOS)
   img=Image.fromarray(frame);img.paste(cel,(ox-w//2,oy+offset),cel);frame=np.asarray(img)
 data=frame.tobytes()
 hold=min(2 if drop or (.035<v<.365 and key=='dos-palmadas') or .24 < v < .61 and any(o[-1] in ('toca','paso','suelta','alza','tira','borra','apoya','palmas','gota') for o in axes) else 3,n-i)
 for _ in range(hold):p.stdin.write(data)
 i+=hold
p.stdin.close()
if p.wait():raise SystemExit(p.returncode)
