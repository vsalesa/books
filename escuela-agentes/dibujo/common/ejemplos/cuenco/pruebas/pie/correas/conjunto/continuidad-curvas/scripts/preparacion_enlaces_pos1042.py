"""Numerical preflight: A1 inner trough, C1 crest continuity, D3 inner face."""
import argparse,csv
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered,X,Y
from preparacion_bandas_pos1042 import model,PLANS as PREPARED

PLANS={
 'A1i':((1004,1024),([1005,1009,1013,1017,1021,1023],[289.5,290.5,289.5,289.5,290.5,291.5]),(-1,1.5),(-5,5),295),
 'C1l':((1194,1208),([1195,1197,1199,1201,1203,1205],[222.5,223.5,222.5,222.5,224.5,225.5]),(-2,1.0),(-4,3),227),
 'D3l':((300,321),([300,304,308,312,316,320],[1279.5,1279.5,1281.5,1277.5,1275.5,1273.5]),(-1.5,1.5),(-3,5),1286),
}

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','candidate','csv'):p.add_argument(name)
 a=p.parse_args()
 ref=lum(registered(a.original))
 rgb=np.asarray(Image.open(a.candidate).convert('RGB'),float)
 base=lum(rgb); owner=np.zeros_like(base,dtype=bool)
 for k in PREPARED:
  sl,d,_=model(k,ref,base);owner[sl]|=abs(d)>1e-7
 guards=((X>=1264)&(X<=1272)&(Y>=255)&(Y<=286))|((X>=1219)&(X<=1247)&(Y>=258)&(Y<=265))
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('id','sigma','held_out_samples','before_rmse','predicted_rmse','max_guard_response','max_delta','support_pixels','out_of_range_channels','max_end_longitudinal_step'))
  for k in PLANS:
   rev=k=='D3l'
   sl,d,ss=model(k,ref.T if rev else ref,base.T if rev else base,plans=PLANS,origin=(175,876) if rev else (876,175))
   prgb=rgb.transpose(1,0,2)[sl] if rev else rgb[sl]
   own=owner.T if rev else owner
   g=guards.T if rev else guards
   nz=abs(d)>1e-7
   assert not ((own[sl]|g[sl])&nz).any()
   own[sl]|=nz
   bad=((d[:,:,None]<-prgb)|(d[:,:,None]>255-prgb)).sum()
   left,right=PLANS[k][0]
   ix=np.arange(d.shape[1]-1)+left-6
   dx=np.diff(d,axis=1)
   ma=float(np.max(abs(dx[:,(ix<left+3)|(ix>=right-3)])))
   for s,n,b0,b1,guard in ss:
    w.writerow((k,s,n,round(float(b0),4),round(float(b1),4),round(float(guard),4),round(float(abs(d).max()),4),int(nz.sum()),int(bad),round(ma,4)))
if __name__=='__main__':main()
