"""Prueba C02: ambas manos levantan el cuenco; la tablilla no se mueve."""
import math,subprocess
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
root=Path(__file__).resolve().parent
im=Image.open(root/'frames/revela.png').convert('RGB');W,H=im.size
data=np.asarray(im)
Y,X=np.mgrid[0:H,0:W].astype('float32');x=X/W;y=Y/H
def smooth(n):
 v=np.clip(n,0,1);return v*v*(3-2*v)
def region(cx,cy,sx,sy):
 d=np.exp(-1.48*((x-cx)/sx)**2-1.6*((y-cy)/sy)**2)
 return np.where(d>.14,(d-.14)/.86,0)
bowl=region(.49,.29,.45,.255)
left=region(.115,.407,.128,.248)
right=region(.848,.275,.15,.20)
# Contactos conservados: las manos siguen al cuenco, muñecas ceden menos.
w=np.maximum(bowl,np.maximum(left*.94,right*.91))
w*=smooth((y-.025)/.1)*smooth((.548-y)/.085)
r=region(.44,.323,.52,.34)*smooth((.54-y)/.11)
p=subprocess.Popen(['ffmpeg','-hide_banner','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','pipe:0','-vf','scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920','-c:v','libx264','-preset','fast','-threads','3','-crf','16','-pix_fmt','yuv420p',str(root/'revela_A_HD.mp4')],stdin=subprocess.PIPE)
i=0
while i<132:
 t=i/24
 amount=float(smooth((t-.35)/2.40))-.08*float(smooth((t-2.85)/.58))
 u=w*(4.5*amount)+(x-.50)*2.8*r*amount
 v=-w*(29*amount) + (x-.52)*4*r*amount
 loc=[np.clip(Y-v*H/764,0,H-1),np.clip(X-u*W/508,0,W-1)]
 rgb=np.stack([map_coordinates(data[:,:,j],loc,order=1,mode='nearest') for j in range(3)],axis=-1).tobytes()
 hold=min(2 if .42<t<2.15 else 3,132-i)
 for _ in range(hold):p.stdin.write(rgb)
 i+=hold
p.stdin.close()
if p.wait():raise SystemExit(p.returncode)
