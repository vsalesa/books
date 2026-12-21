"""Measure reference flank candidates separately at the A3 and B3 interfaces."""
import argparse,csv
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import registered,lum,asim

# Band, dominant signed change, and material-side sampling direction.
# These hand-audited windows reject unrelated peaks. A strong peak alone is not ownership.
SPECS={
 'A3':'y', 'B3':'x',
}
BOXES={'A3':(1047,322,1081,349),'B3':(1127,299,1151,334)}
def bands(k,img,st):
 if k=='A3':
  near=(1058 if img=='ref' else 1053)+max(0,(st-328)*.30)
  return ((near,near+7,-1),(near+3,near+13,1))
 near=312+(st-1130)*.40
 return ((near-2,near+3,-1),(near+4,near+12,1))

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','retained','candidate','csv','plate'):p.add_argument(name)
 a=p.parse_args()
 ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
 assert all(v.shape==(259,434,3) for v in ims)
 plate=Image.new('RGB',(765,480),'#f4ede3')
 d=ImageDraw.Draw(plate); y0=0
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('zone','image','sigma','station','transition','coord','signed_strength','boundary_max'))
  for k,axis in SPECS.items():
   l,t,r,b=BOXES[k]
   stations=range(328,347,2) if axis=='y' else range(1130,1149,2)
   for j,(im,tag) in enumerate(zip(ims,('ref','992','1043'))):
    xx=6+j*254
    d.text((xx,y0),f'{k}  {tag}',fill='black')
    plate.paste(asim(im[t-175:b-175,l-876:r-876]).resize(((r-l)*6,(b-t)*6),Image.Resampling.NEAREST),(xx,y0+16))
    for sigma in (.65,1.15,1.65):
     z=gaussian_filter(lum(im),sigma)
     for st in stations:
      for i,(lo,hi,sign) in enumerate(bands(k,tag,st)):
       v=np.arange(np.ceil(lo-.5),np.floor(hi-.5)+1,dtype=int)
       if axis=='y':g=sign*(z[st-175,v+1-876]-z[st-175,v-876])
       else:g=sign*(z[v+1-175,st-876]-z[v-175,st-876])
       idx=int(np.argmax(g)); coord=v[idx]+.5
       edge=idx in (0,len(g)-1)
       w.writerow((k,tag,sigma,st,i,coord,round(float(g[idx]),4),int(edge)))
       if sigma==1.15 and not edge and g[idx]>=4:
        px=xx+((coord if axis=='y' else st)-l)*6
        py=y0+16+((st if axis=='y' else coord)-t)*6
        d.ellipse((px-2,py-2,px+2,py+2),fill='#ffd533' if sign<0 else '#e22638')
   y0+=16+(b-t)*6+10
 plate.crop((0,0,765,y0)).save(a.plate,quality=94)
if __name__=='__main__':main()
