"""Actuación por poses A: la punta de carbón deja un trazo por contacto.
Coordenadas de referencia 470x836; cámara y mano de apoyo fijas."""
from pathlib import Path
import math,json,subprocess
import numpy as np
from scipy.interpolate import RBFInterpolator, PchipInterpolator
from scipy.ndimage import map_coordinates
from PIL import Image,ImageDraw,ImageFilter
root=Path(__file__).resolve().parent
src=Image.open(root/'frames/carbon.png').convert('RGB')
W,H=src.size
data=np.asarray(src)
K=[
[0,0,0,0.22,0],[.38,0,0,.24,0],[.71,2,1,.62,1],[1.08,9,4,.72,1],
[1.49,18,8,.65,1],[1.9,27,11,.81,1],[2.25,36,10,.64,1],[2.57,44,7,.55,1],
[2.94,51,10,.67,1],[3.25,59,15,.58,1],[3.55,64,18,.40,1],
[3.86,66,19,.25,1],[4.12,66,18,.04,0],[4.42,67,13,0,0],[5.50,67,13,0,0]]
D=np.array(K)
cur=PchipInterpolator(D[:,0],D[:,1:],axis=0)
pin=np.array([(15,70),(210,118),(460,110),(456,280),(367,323),(423,380),
 (378,434),(356,487),(352,531),(311,576),(270,604),(247,580),(217,467),
 (203,460),(174,442),(126,410),(76,419),(343,382),(267,373),(297,440),
 (7,464),(20,625),(43,795),(250,830),(456,831),(464,670),
 (237,479),(225,492),(212,516),(192,548),(161,559),(147,592),(137,627),(121,657),(107,678),(145,645),(165,620),(97,609),(76,578),(83,544)],dtype='float32')
scl=np.array([W/470,H/836],dtype='float32')
pins=pin*scl
weights=np.zeros((len(pin),2,3))
for j,xw,yw,pw in [
 (26,1,1,0),(27,.97,.99,.7),(28,.87,.95,1),(29,.70,.79,.55),(30,.61,.68,.3),(31,.47,.54,.12),
 (32,.31,.39,0),(33,.18,.28,0),(34,.12,.17,0),(35,.32,.38,0),(36,.48,.56,.14),(37,.33,.41,.13),(38,.35,.45,.16),(39,.53,.60,.25)]:
 weights[j]=[[xw,0,pw*.6],[0,yw,pw*4.2]]
iy,ix=np.mgrid[0:H:3,0:W:3]
q=np.column_stack([ix.ravel(),iy.ravel()])
r=RBFInterpolator(pins,weights.reshape(len(pin),6),kernel='thin_plate_spline',smoothing=.7)(q)
maps=np.stack([np.asarray(Image.fromarray(r[:,i].reshape(iy.shape).astype('float32')).resize((W,H),Image.Resampling.BICUBIC)) for i in range(6)],axis=-1).reshape(H,W,2,3)
yy,xx=np.mgrid[0:H,0:W].astype('float32')
mask=np.clip((xx-W*.11)/(W*.10),0,1)*np.clip((W*.75-xx)/(W*.084),0,1)*np.clip((yy-H*.51)/(H*.049),0,1)*np.clip((H*.89-yy)/(H*.062),0,1)
maps*=mask[:,:,None,None]
tip=np.array([243,477],dtype='float32')*scl
def pstate(t):
 v=cur(float(np.clip(t,0,5.5)))
 return np.array([v[0]*.63,v[1]*.70,v[2],v[3]],dtype='float32')
def delta(v): return (maps*np.array([v[0],v[1],v[2]-.2])[None,None,None,:]).sum(axis=-1)*scl
def tracked(t):
 v=pstate(t); c=np.array([v[0],v[1],v[2]-.2],dtype='float32')
 pos=tip.copy()
 for _ in range(10):
    loc=[np.array([pos[1]]),np.array([pos[0]])]
    vxy=np.array([sum(c[j]*map_coordinates(maps[:,:,ch,j],loc,order=1,mode='nearest')[0] for j in range(3)) for ch in range(2)])*scl
    pos=pos*.24+(tip+vxy)*.76
 return pos
sample=np.arange(.71,3.87,.022)
points=[tracked(t) for t in sample]
def render(t):
 v=pstate(t); d=delta(v)
 xy=[np.clip(yy-d[:,:,1],0,H-1),np.clip(xx-d[:,:,0],0,W-1)]
 rgb=np.stack([map_coordinates(data[:,:,i],xy,order=1,mode='nearest') for i in range(3)],axis=-1)
 im=Image.fromarray(rgb)
 r=Image.new('L',(W,H));draw=ImageDraw.Draw(r)
 for i,(a,b) in enumerate(zip(sample,sample[1:])):
    if b>t-.055:break
    pa,pb=points[i],points[i+1]
    pressure=pstate(b)[2]
    strength=int(110+75*pressure)
    draw.line([tuple(pa),tuple(pb)],fill=strength,width=max(2,round((.59+pressure*1.51)*scl[0])))
 r=r.filter(ImageFilter.GaussianBlur(radius=.38))
 im.paste((72,66,61),(0,0,W,H),r)
 return im
# Cadencia A, dos fotogramas solo durante el contacto con el barro.
out=root/'poses_carbon_refinadas';out.mkdir(exist_ok=True)
manifest=[]
frame=0
while frame<132:
 t=frame/24
 use=2 if .70<=t<=3.88 else 3
 use=min(use,132-frame)
 name=f'{len(manifest)+1:03}.png'
 p=out/name
 if not p.exists():render(t).save(p,compress_level=2)
 manifest.append({'archivo':name,'fotograma':frame+1,'exposicion':use,'segundo':t})
 frame+=use
(root/'poses_carbon.json').write_text(json.dumps({'fps_video':24,'poses_directrices':K,'exposiciones':manifest},indent=2)+'\n')
