"""Probe registration sensitivity and competing edge peaks, no painting."""
import argparse,csv,itertools
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.signal import find_peaks
from lote_planos_1015 import registered,lum,asim
from pares_anchura_pos1042 import PLANS,SIGMAS

BOXES={'A':(1043,320,1137,352),'B':(1140,268,1180,348),
       'C':(1156,176,1191,237),'D':(1244,268,1308,299)}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','candidate','csv','plate'):p.add_argument(name)
 a=p.parse_args()
 ims=[registered(a.original),np.asarray(Image.open(a.candidate).convert('RGB'),float)]
 assert all(v.shape==(259,434,3) for v in ims)
 plate=Image.new('RGB',(792,1040),'#eee6da')
 draw=ImageDraw.Draw(plate); y0=0
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('zone','station','image','sigma','dx','dy','edge','peak_px','strength','runner_ratio'))
  for k,(axis,a0,c0,slope,nwin,pwin) in PLANS.items():
   off=np.arange(nwin[0]-1,pwin[1]+1.5,.5); pos=off[:-1]+.25; norm=np.hypot(slope,1)
   l,t,r,b=BOXES[k]
   for j,im in enumerate(ims):
    ref=j==0; label='ref' if ref else '1042'; x0=8+392*j
    pic=asim(im[t-175:b-175,l-876:r-876]).resize(((r-l)*4,(b-t)*4),Image.Resampling.NEAREST)
    plate.paste(pic,(x0,y0+16));draw.text((x0,y0),f'{k}  {label}',fill='black')
    for s in SIGMAS:
     field=gaussian_filter(lum(im),s)
     for dx,dy in (list(itertools.product((-.75,0,.75),repeat=2)) if ref else [(0,0)]):
      for st in range(a0-8,a0+9,2):
       center=c0+slope*(st-a0)
       base=st-off*slope/norm; cross=center+off/norm
       x,y=(base,cross) if axis=='x' else (cross,base)
       diff=2*np.diff(map_coordinates(field,[y-175+dy,x-876+dx],order=1))
       for edge,sign,(lo,hi) in (('neg',-1,nwin),('pos',1,pwin)):
        v=sign*diff; hits=np.flatnonzero((pos>=lo)&(pos<=hi)); k0=hits[np.argmax(v[hits])]
        candidates=find_peaks(v)[0]
        rivals=[float(v[q]) for q in candidates if q in hits and abs(pos[q]-pos[k0])>=2]
        ratio=max(rivals,default=0)/max(float(v[k0]),1e-9)
        w.writerow((k,st,label,s,dx,dy,edge,float(pos[k0]),round(float(v[k0]),3),round(ratio,3)))
        if s==1.15 and dx==dy==0:
         u=pos[k0]; aa=st-u*slope/norm; cc=center+u/norm
         xx,yy=(aa,cc) if axis=='x' else (cc,aa)
         px=x0+(xx-l)*4; py=y0+16+(yy-t)*4
         draw.ellipse((px-2,py-2,px+2,py+2),fill='#ffd533' if sign<0 else '#e22638')
   y0+=16+(b-t)*4+9
 plate.crop((0,0,792,y0)).save(a.plate,quality=95)
if __name__=='__main__':main()
