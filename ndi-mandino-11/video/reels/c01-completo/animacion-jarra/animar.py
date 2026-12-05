"""Animática C01: giro, inspección y retirada, en cámara fija.
Poses definidas a mano. El dibujo sigue siendo el original; se anima por
deformación local interpolada, no por desplazamiento del encuadre."""
from pathlib import Path
import numpy as np
from scipy.interpolate import RBFInterpolator, PchipInterpolator
from scipy.ndimage import map_coordinates
from PIL import Image,ImageDraw,ImageFont
import json,subprocess
root=Path(__file__).resolve().parent
src=Image.open(root/'base.jpg').convert('RGB')
W,H=src.size
# Controles, en el sistema de referencia de la lámina original.
points=np.array([(10,210),(200,180),(460,180),(16,300),(200,310),(290,320),
 (10,385),(64,363),(150,401),(213,417),(263,451),(333,478),(432,536),
 (337,255),(275,330),(425,241),(450,325),
 (37,530),(97,569),(123,690),(18,769),(452,750),(255,659),(200,530),
 (10,830),(235,831),(450,831)],float)
# Los tres canales distinguen el giro de la pieza, la flexión del pulgar
# y el desplazamiento del índice. Los signos definen el sentido de cada gesto.
D=np.zeros((len(points),2,3))
def put(ch,values):
 for i,dx,dy in values:D[i,:,ch]=[dx,dy]
put(0,[(6,1,7),(7,7,3),(8,17,-4),(9,9,-2),(10,6,-3),(11,4,-3),(14,3,-2),
       (17,2,1),(18,3,-2),(19,4,-2),(22,18,-2),(23,19,-2),(25,12,0)])
put(1,[(8,1,0),(9,-39,-16),(10,-31,-10),(11,-19,-6),(12,-4,-1),(14,-2,0),(16,-1,0),(23,-3,1)])
put(2,[(5,0,-1),(13,-7,7),(14,-11,11),(15,-1,3),(16,-4,4),(9,-2,0)])
# 12 poses anotadas, cuidadosamente espaciadas. Al final el pulgar
# se aparta y el índice sostiene la pieza: no se invierte el giro.
poses=[
 [0.00,-.72,.60,.24,'Agarre inicial'],
 [.32,-.72,.60,.24,'Quietud'],
 [.64,-.62,.50,.40,'Preparar el giro'],
 [1.01,-.36,.40,.65,'Cargar peso hacia el índice'],
 [1.47,.16,.28,.66,'Girar la pieza'],
 [1.92,.55,.18,.51,'La grieta queda a la vista'],
 [2.26,.62,.22,.35,'Frenar el giro'],
 [2.66,.62,.53,.23,'El pulgar se acerca a la grieta'],
 [3.04,.62,.86,.12,'Rozar el borde'],
 [3.25,.62,.72,.12,'Detener el dedo'],
 [3.70,.62,-.21,.20,'Retirar el pulgar'],
 [4.24,.62,-.39,.26,'Sostener sin girar más'],
 [5.50,.62,-.39,.26,'Pausa final'],
]
times=np.array([p[0] for p in poses]); curve=PchipInterpolator(times,np.array([p[1:4] for p in poses]),axis=0)
(root/'poses.json').write_text(json.dumps({'fps':24,'exposicion_fotogramas':3,'duracion':5.5,'canales':['giro','pulgar','indice'],'poses':poses},ensure_ascii=False,indent=2)+'\n')
yy,xx=np.mgrid[0:H,0:W].astype('float32')
queries=np.stack([xx.ravel(),yy.ravel()],axis=-1)
warp=RBFInterpolator(points,D.reshape(len(points),6),kernel='thin_plate_spline',smoothing=.25,degree=1)(queries).reshape(H,W,2,3).astype('float32')
# Quietud estricta en la estantería y en el borde alto del cuadro.
m=np.clip((yy-183)/45,0,1);m=m*m*(3-2*m);warp*=m[:,:,None,None]
orig=np.asarray(src)
def draw(t):
 v=np.clip(curve(max(0,min(float(t),times[-1]))),-1,1).astype('float32')
 delta=np.sum(warp*v,axis=-1)
 coords=[np.clip(yy-delta[:,:,1],0,H-1),np.clip(xx-delta[:,:,0],0,W-1)]
 rgb=np.stack([map_coordinates(orig[:,:,k],coords,order=1,mode='nearest') for k in range(3)],axis=-1)
 return Image.fromarray(rgb)
frames=root/'poses';frames.mkdir(exist_ok=True)
contact=Image.new('RGB',(800,1160),'#e9e3d6');c=ImageDraw.Draw(contact)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(t,_,__,___,label) in enumerate(poses):
 im=draw(t);im.save(frames/f'{i+1:02}.jpg',quality=91,optimize=True)
 if i==12:continue
 a=i%4*200;b=i//4*385
 sm=im.resize((190,337),Image.Resampling.LANCZOS)
 contact.paste(sm,(a+5,b+6));c.text((a+7,b+347),f'{t:.2f} s',fill='#2d2b24',font=font)
contact.save(root/'CONTACTO_POSES.jpg',quality=90,optimize=True)
output=root/'C01_GIRO_JARRA_POR_POSES.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','24','-i','pipe:0','-vf','scale=540:960:flags=lanczos','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(output)],stdin=subprocess.PIPE)
drawings=root/'dibujos';drawings.mkdir(exist_ok=True)
for i in range(44):
 im=draw(i/8)
 im.save(drawings/f'{i+1:02}.jpg',quality=84,optimize=True)
 for _ in range(3):p.stdin.write(im.tobytes())
p.stdin.close()
if p.wait():raise SystemExit(p.returncode)
print(output)
