"""Pequeño plano por poses de reacción de Elian y llegada de Daro.
Reparte el peso entre los pies. Cada personaje se mueve en su propia zona."""
from pathlib import Path
import math,subprocess
import numpy as np
from PIL import Image
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import map_coordinates
root=Path(__file__).resolve().parent
im=Image.open(root/'frames/daro.png').convert('RGB');W,H=im.size
img=np.asarray(im)
yy,xx=np.mgrid[0:H,0:W].astype('float32');x=xx/W*470;y=yy/H*836
pin=np.array([(5,20),(200,100),(450,130),(465,410),(420,478),(205,435),(205,254),(110,522),(130,450),(150,421),(181,400),(179,368),(142,336),(110,336),(70,370),(65,413),(274,256),(280,438),(296,427),(281,401),(267,388),(281,347),(281,319),(251,360),(233,362),(231,391),(231,334),(312,438),(330,446),(352,443),(375,435),(395,366),(387,257),(348,252),(347,307),(343,355),(344,381),(335,414),(337,423),(354,421),(353,435),(365,375),(371,341),(391,449),(194,610),(362,630),(465,802),(24,821)],float)
weights=np.zeros((len(pin),2,3))
for ch,values in enumerate([
 [(9,2,-1),(10,6,-3),(11,6,-4),(12,4,-5),(13,3,-4),(14,2,-4),(15,1,-1)],
 [(33,1,-3),(34,1,-3),(35,1,-1),(36,1,-2),(37,3,-6),(38,4,-9),(39,-2,2),(40,-1,0),(41,1,-2),(42,1,-2)],
 [(19,2,-5),(20,-1,-1),(21,1,-2),(22,1,-2),(23,-1,-1),(24,1,-1),(25,1,-2),(26,1,-2)]
]):
 for i,a,b in values:weights[i,:,ch]=[a,b]
ys,xs=np.mgrid[0:H:3,0:W:3]
a=RBFInterpolator(pin,weights.reshape(len(pin),6),kernel='thin_plate_spline',smoothing=.9)(np.c_[xs.ravel()/W*470,ys.ravel()/H*836])
rig=np.stack([np.asarray(Image.fromarray(a[:,i].reshape(xs.shape).astype('float32')).resize((W,H),Image.Resampling.BICUBIC)) for i in range(6)],axis=-1).reshape(H,W,2,3)
def sm(v):
 z=np.clip(v,0,1);return z*z*(3-2*z)
mask=(sm((y-280)/24)*sm((455-y)/28)*sm((201-x)/12))+(sm((x-210)/18)*sm((400-x)/18)*sm((y-230)/22)*sm((450-y)/16))
rig*=mask[:,:,None,None]
out=root/'llegada_A_HD.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','pipe:0','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','fast','-threads','3','-crf','16','-pix_fmt','yuv420p',str(out)],stdin=subprocess.PIPE)
for i in range(32):
 t=i/8
 head=float(sm((t-.35)/.8))*float(sm((3.96-t)/.55))
 step=math.sin(math.pi*max(0,min(1,(t-.15)/1.85)))**2 + .75*math.sin(math.pi*max(0,min(1,(t-1.95)/1.85)))**2
 mule=math.sin(math.pi*max(0,min(1,(t-.45)/1.85)))**2 + .57*math.sin(math.pi*max(0,min(1,(t-2.25)/1.5)))**2
 d=np.sum(rig*np.array([head,step,mule])[None,None,None,:],axis=-1)
 xy=[np.clip(yy-d[:,:,1]*H/836,0,H-1),np.clip(xx-d[:,:,0]*W/470,0,W-1)]
 rgb=np.stack([map_coordinates(img[:,:,k],xy,order=1,mode='nearest') for k in range(3)],axis=-1).tobytes()
 for _ in range(3):p.stdin.write(rgb)
p.stdin.close()
if p.wait():raise SystemExit(p.returncode)
