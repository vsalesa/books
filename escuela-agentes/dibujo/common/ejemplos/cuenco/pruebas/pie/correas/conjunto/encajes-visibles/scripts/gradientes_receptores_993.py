"""One study render. Derive normalized signed contrasts from separated samples;
compute a smooth illumination field over the study. Never composite reference pixels.
python gradientes_receptores_993.py ORIGINAL.png ESTUDIO_992.png OUTPUT_DIR
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates, gaussian_filter

OX,OY=876,175
L=np.array([.213,.715,.072])
# axis of displacement, station positions, center of receiving ramp, receiving window,
# offsets for receiving/counterpart used to measure contrast, fractional target and max added Y.
S={
 'A3':('x',[326,334,342,350,358,366],[1058,1060,1062,1063,1063,1060],(-18,-1),(-7,8),.64,24),
 'B4':('y',[1188,1193,1198,1203,1208],[352,351,350,348,347],(1,9),(5,-4),.77,29),
 'D4':('y',[1258,1263,1268,1273,1278],[329,328,327,326,325],(1,8),(4,-4),.64,26),
}
BOX={'A':(146,143,224,202),'B':(282,150,348,196),'D':(360,137,419,178)}
def ease(p):
 t=np.clip(p,0,1);return t*t*(3-2*t)
def gate(q,l,r,f):
 return ease((q-l)/f)*ease((r-q)/f)
def byte(a):return np.rint(a).clip(0,255).astype('uint8')
def panel(seq,names,box,scale,out):
 a,b,c,d=box
 w,h=(c-a)*scale,(d-b)*scale
 z=Image.new('RGB',(3*(w+8),2*(h+26)),'#f3efe6')
 g=ImageDraw.Draw(z);f=ImageFont.truetype('DejaVuSans.ttf',14)
 for i,(p,name) in enumerate(zip(seq,names)):
  x,y=i%3*(w+8),i//3*(h+26);g.text((x+4,y+2),name,font=f,fill='#232323')
  z.paste(p.crop(box).resize((w,h),Image.Resampling.BICUBIC),(x+4,y+22))
 z.save(out,quality=88)
def read(lum,axis,at,ref,offset,sz=1):
 t,r=(ref+offset-OX,at-OY) if axis=='x' else (at-OX,ref+offset-OY)
 return float(np.median(lum[r-sz:r+sz+1,t-sz:t+sz+1]))
def main(original,base,dest):
 p=Path(dest);p.mkdir(parents=True,exist_ok=True)
 B=Image.open(base).convert('RGB'); a=np.asarray(B,float)
 assert a.shape==(259,434,3)
 yy,xx=np.indices(a.shape[:2],dtype=float);y,x=yy+OY,xx+OX
 raw=np.asarray(Image.open(original).convert('RGB'))
 mat=(237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy)
 src=np.stack([map_coordinates(raw[...,k],mat,order=1) for k in range(3)],-1)
 bL,oL=a@L,src@L
 # Fit only the low-frequency correction amount along the contact, with explicit taper.
 # The study's original short-scale residual remains in a, since dY is added rather than replacing samples.
 field=np.zeros_like(bL);own=np.zeros_like(bL,dtype=np.uint8); observed={}
 for i,(k,(axis,steps,ctr,(lo,hi),(rec,opp),ratio,limit)) in enumerate(S.items(),1):
  u,v=(y,x) if axis=='x' else (x,y)
  center=PchipInterpolator(steps,ctr)(np.clip(u,steps[0],steps[-1]))
  measured=[]
  for at,c in zip(steps,ctr):
   oC=read(oL,axis,at,c,rec)-read(oL,axis,at,c,opp)
   bC=read(bL,axis,at,c,rec)-read(bL,axis,at,c,opp)
   measured.append((at,c,oC,bC,float(np.clip(ratio*oC-bC,0,limit))))
  if not any(r[-1]>0 for r in measured):raise ValueError(k)
  observed[k]=measured
  gains=np.array([r[-1] for r in measured])
  # Smooth the fit so texture or a bright knot cannot create an isolated stripe.
  padded=np.pad(gains,1,mode='edge')
  smoothed=np.convolve(padded,[.25,.5,.25],mode='valid')
  peak=PchipInterpolator(steps,smoothed)(np.clip(u,steps[0],steps[-1]))
  cross=v-center
  conf=gate(u,steps[0]-3,steps[-1]+3,7)*gate(cross,lo,hi,4.0 if k=='A3' else 2.8)
  delta=peak*conf
  mask=conf>0
  assert not np.any(mask & (own>0)),k
  field[mask]=delta[mask];own[mask]=i
 z=byte(a+field[...,None]);changed=np.any(z!=a,axis=-1)
 assert not np.any(changed & (own==0))
 for i,k in enumerate(S,1):assert np.any(changed&(own==i)),k
 assert not np.any(changed & (x>=1249)&(x<=1284)&(y>=262)&(y<=292))
 nL=z@L
 with (p/'medidas_993.csv').open('w',newline='') as fp:
  w=csv.writer(fp);w.writerow(['id','axis','station','contact_center','original_relative_Y','992_relative_Y','993_relative_Y','target_adjust_cap_Y','changed_pixels'])
  for i,(k,(axis,steps,ctr,_,(rec,opp),_,_)) in enumerate(S.items(),1):
   ct=int(np.count_nonzero(changed&(own==i)))
   for at,c,oC,bC,lim in observed[k]:
    nC=read(nL,axis,at,c,rec)-read(nL,axis,at,c,opp)
    w.writerow([k,axis,at,c,round(oC,1),round(bC,1),round(nC,1),round(lim,1),ct])
   print(k,ct)
 print('total',changed.sum())
 O,N=Image.fromarray(src),Image.fromarray(z)
 red=byte(a*.42+146);red[changed]=[223,25,48]
 heat=byte(a*.33+156)
 heat[changed]=byte(np.stack([80+4*field,212-2*field,207-3*field],-1))[changed]
 imgs=[O,B,N,Image.fromarray(red),Image.blend(O,N,.5),Image.fromarray(heat)]
 names=['Original','992','993','Red vs 992','Orig. / 993 50%','Y field']
 for tag,box in {'PIE':(0,0,434,259),**BOX}.items():
  panel(imgs,names,box,1 if tag=='PIE' else 2,p/f'RECEPTORES_993_{tag}.jpg')
 N.save(p/'RECEPTORES_993_ESTUDIO.png')
if __name__=='__main__':main(*sys.argv[1:])
