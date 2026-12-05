"""Planos de apertura: agua y casco, o dos pescadores y su red.
Más exposiciones durante el tirón; paredes, muelle y horizonte fijos.
Genera tres segundos únicos con un final que permite repetir el vaivén."""
from pathlib import Path
import math,sys,subprocess
import numpy as np
from PIL import Image
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import map_coordinates
root=Path(__file__).resolve().parent
mode=sys.argv[1]
duration=float(sys.argv[2])
max_frames=round(duration*24)
src=Image.open(root/'frames'/('redes.png' if mode=='redes' else 'p01.jpg')).convert('RGB')
W,H=src.size
img=np.asarray(src)
ys,xs=np.mgrid[0:H,0:W].astype('float32');x=xs/W*470;y=ys/H*836
def smooth(v):
 a=np.clip(v,0,1);return a*a*(3-2*a)
def gauss(cx,cy,sx,sy):
 return np.exp(-((x-cx)/sx)**2-((y-cy)/sy)**2)
if mode=='redes':
 # Pies clavados, dos torsos, brazos e índice de la red por separado.
 pin=np.array([(15,100),(210,100),(465,120),(20,385),(204,367),(300,444),
  (98,436),(79,461),(100,478),(112,507),(124,521),(104,536),(81,578),(72,600),
  (160,457),(155,475),(162,502),(152,520),(186,504),(196,524),(193,546),(185,574),(211,568),
  (119,544),(140,561),(172,579),(162,601),(126,596),(261,597),(277,684),(428,781)],float)
 v=np.zeros((len(pin),2))
 for j,a,b in [(6,-3,-5),(7,-4,-7),(8,1,-7),(9,3,-12),(10,4,-18),(11,3,-10),(14,2,-5),(15,4,-5),(16,3,-6),(17,-2,-13),(18,-3,-10),(19,-4,-15),(20,-1,-9),(23,3,-16),(24,0,-13),(25,-1,-12),(26,0,-7),(27,1,-5)]:
    v[j]=[a,b]
 yl,xl=np.mgrid[0:H:3,0:W:3]
 r=RBFInterpolator(pin,v,kernel='thin_plate_spline',smoothing=1.2)(np.c_[xl.ravel()/W*470,yl.ravel()/H*836])
 rig=np.stack([np.asarray(Image.fromarray(r[:,i].reshape(xl.shape).astype('float32')).resize((W,H),Image.Resampling.BICUBIC)) for i in range(2)],axis=-1)
 rig*= (smooth((x-38)/36)*smooth((231-x)/23)*smooth((y-413)/24)*smooth((622-y)/27))[:,:,None]
 water=smooth((y-486)/17)*smooth((x-(226+np.maximum(0,y-596)*.83))/28)*smooth((838-y)/33)
else:
 boat=smooth((x-109)/18)*smooth((355-x)/18)*smooth((y-224)/26)*smooth((475-y)/15)
 water=smooth((y-444)/17)*smooth((x-(0 if False else np.clip((y-525)*.62,0,192)))/20)*smooth((350-x)/22)*smooth((699-y)/26)
def frame(t):
 phase=t*2*math.pi/duration
 waterphase=t*2*math.pi/3.25
 if mode=='redes':
    # Fase de flexión y tirón: la red responde un poco más tarde que las manos.
    h=(1-math.cos(phase))*.47 + .095*math.sin(phase*1.65)
    rx=rig[:,:,0]*h
    ry=rig[:,:,1]*h
    ry+=2.2*gauss(147,558,52,30)*math.sin(phase-.5)
 else:
    # Barco: balanceo alrededor de la línea de flotación; reflejo más abajo.
    angle=.023*math.sin(phase)
    rx=boat*(-angle*(y-444)+1.4*math.sin(phase*.93))
    ry=boat*(angle*(x-241)+2.5*math.sin(phase+.2))
 rx+=water*(2.5*np.sin(y*.276+waterphase)+.95*np.sin(y*.61-waterphase*1.74+x*.014))
 ry+=water*(1.15*np.sin(y*.198-waterphase+x*.046))
 coords=[np.clip(ys-ry*H/836,0,H-1),np.clip(xs-rx*W/470,0,W-1)]
 rgb=np.stack([map_coordinates(img[:,:,i],coords,order=1,mode='nearest') for i in range(3)],axis=-1)
 # Las crestas luminosas se desplazan únicamente por la máscara del agua.
 light=water*(1.0*np.sin(x*.054+y*.36+phase)+.7*np.sin(y*.49-phase*2))
 return np.clip(rgb.astype(np.float32)+light[:,:,None],0,255).astype(np.uint8)
output=root/(mode+'_A_HD.mp4')
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','pipe:0','-vf','scale=1080:1920:flags=lanczos','-c:v','libx264','-preset','fast','-threads','3','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(output)],stdin=subprocess.PIPE)
i=0
while i<max_frames:
 t=i/24
 use=2 if mode=='redes' and .20*duration<t<.56*duration else 3
 use=min(use,max_frames-i)
 q=frame(t).tobytes()
 for j in range(use):p.stdin.write(q)
 i+=use
p.stdin.close()
if p.wait():raise SystemExit(p.returncode)
