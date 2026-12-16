"""One study render from 992. Usage: python lote_curvas_994.py ORIGINAL.png ENCAJES_992_ESTUDIO.png OUTPUT."""
from pathlib import Path
import csv
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d,map_coordinates

# axis, longitudinal knots, edge in study, intended relative displacement,
# independent controls. Absolute image locations are mapped to same registered crop.
CONFIG = {
 'A1': ('y', [941,950,958,966,974], [319,314,310,307,305], [0,-1.5,-2,0,0], [(950,312),(958,307),(966,306)]),
 'B2': ('y', [1129,1136,1143,1150,1157], [276,277,278,283,285], [0,0,1.5,0,0], [(1136,277),(1143,280),(1150,283)]),
 'B3': ('y', [1115,1122,1129,1136,1143], [313,314,317,320,324], [0,2,1,0,0], [(1115,313),(1122,317),(1129,318)]),
 'C4': ('x', [195,199,202,204,208,210,215,220], [1278,1278,1277,1276,1274,1273,1268,1265], [0,-2,-1.5,0,2,3,0,0], [(200,1275),(202,1275),(204,1276),(206,1277),(208,1277),(210,1278)]),
}
BOXES={'A1':(55,96,134,170),'B2':(235,78,300,133),'B3':(226,122,292,170),'C4':(366,10,428,49)}
def main(original,study,destination):
 dest = Path(destination); dest.mkdir(parents=True,exist_ok=True)
 raw = np.asarray(Image.open(original).convert('RGB'))
 im = Image.open(study).convert('RGB')
 if im.size != (434,259): raise ValueError('Expected registered study')
 b = np.asarray(im)
 y,x = np.indices(b.shape[:2],dtype=float)
 matrix=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
 o=Image.fromarray(np.stack([map_coordinates(raw[...,k],matrix,order=1) for k in range(3)],-1))
 domain=np.zeros(x.shape,bool); dx=x.copy(); dy=y.copy()
 regions={}
 for key,(axis,knots,profile,shift,_) in CONFIG.items():
  longitudinal,normal=(x+876,y+175) if axis=='y' else (y+175,x+876)
  t=np.clip(longitudinal,knots[0],knots[-1])
  signed=normal-PchipInterpolator(knots,profile)(t)
  # Fade within 10 px of the measured edge; the paired edge and knot remain outside.
  weight=.5+.5*np.cos(np.pi*np.clip(abs(signed)/10,0,1))
  delta=PchipInterpolator(knots,shift)(t)*weight
  u=delta!=0
  if np.any(u & domain):raise ValueError('Overlapping interventions')
  domain|=u; regions[key]=u
  if axis=='y':dy-=delta
  else:dx-=delta
 # One study render; no reference pixels enter the candidate.
 candidate=np.stack([map_coordinates(b[...,k],(dy,dx),order=1) for k in range(3)],-1)
 diff=np.any(b!=candidate,axis=-1)
 if np.any(diff & ~domain) or np.any(diff[100:,389:]):raise ValueError('Protected pixels changed')
 n=Image.fromarray(candidate)
 n.save(dest/'CURVAS_994_ESTUDIO.png')
 red=np.array(n.convert('L').convert('RGB'));red[diff]=(235,30,44)
 imgs=[o,im,n,Image.fromarray(red),Image.blend(o,n,.5)]
 names=['Original','992','994','Red / 992','Original / 994 50%']
 for key,box in {'PIE':(0,0,434,259),**BOXES}.items():
  z=1 if key=='PIE' else 3
  w,h=(box[2]-box[0])*z,(box[3]-box[1])*z; w=max(w,133)
  c=Image.new('RGB',(3*(w+8)+8,2*(h+26)+8),'#f4f0e9');d=ImageDraw.Draw(c);f=ImageFont.truetype('DejaVuSans.ttf',14)
  for i,(pic,title) in enumerate(zip(imgs,names)):
   xx=8+i%3*(w+8); yy=4+i//3*(h+26)
   d.text((xx,yy),key+' '+title,font=f,fill='#232323')
   pic=pic.crop(box);c.paste(pic.resize((pic.width*z,pic.height*z),Image.Resampling.NEAREST),(xx,yy+22))
  c.save(dest/f'CURVAS_994_{key}.jpg',quality=84)
 lums=[np.asarray(z.convert('L'),dtype=float) for z in (o,im,n)]
 with (dest/'curvas_994.csv').open('w',newline='') as fp:
  wr=csv.writer(fp);wr.writerow(['id','station','axis','original_candidate','original','study_992','study_994','pixels_in_region'])
  for key,(axis,_,_,_,anchors) in CONFIG.items():
   sign=-1 if key=='B2' else 1
   for at,marked in anchors:
    low=marked-7;hi=marked+8
    findings=[]
    for lum in lums:
     v=lum[at-175,low-876:hi-876] if axis=='x' else lum[low-175:hi-175,at-876]
     g=sign*np.gradient(gaussian_filter1d(v,1.1))
     findings.append(int(np.argmax(g[2:-2]))+2+low)
    wr.writerow([key,at,axis,marked,*findings,np.count_nonzero(diff&regions[key])])
 print('Non-identical pixels:',int(diff.sum()))
if __name__=='__main__':main(*sys.argv[1:])
