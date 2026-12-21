"""Numerical preflight: independent A3 leather face, B2 entry and D5 skin."""
import argparse,csv
import numpy as np
from PIL import Image
from lote_planos_1015 import lum,registered,X,Y
from preparacion_bandas_pos1042 import model,PLANS as BANDS
from preparacion_enlaces_pos1042 import PLANS as LINKS

PLANS={
 'A3l':((323,346),([323,326,329,332,335,338,341,344],[1061.5,1063.5,1064.5,1064.5,1065.5,1066.5,1067.5,1068.5]),(-1,1.5),(-2,6),1073),
 'B2l':((1164,1175),([1166,1169,1172,1174],[288.5,289.5,290.5,291.5]),(-2,1.5),(-5,5),297),
 'D5p':((262,273),([263,266,269,272],[1255,1255,1255,1256]),(-2,3),(-3,6),1264),
}

def fields(ref,base):
 for table in (BANDS,LINKS,PLANS):
  for k in table:
   rev=k in ('D3l','A3l','D5p')
   sl,d,ss=model(k,ref.T if rev else ref,base.T if rev else base,plans=table,origin=(175,876) if rev else (876,175))
   yield (k,(sl[1],sl[0]) if rev else sl,d.T if rev else d,ss)

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','candidate','csv'):p.add_argument(name)
 a=p.parse_args()
 ref=lum(registered(a.original))
 rgb=np.asarray(Image.open(a.candidate).convert('RGB'),float)
 base=lum(rgb); owner=np.zeros_like(base,dtype=bool)
 guards=((X>=1264)&(X<=1272)&(Y>=255)&(Y<=286))|((X>=1219)&(X<=1247)&(Y>=258)&(Y<=265))
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('id','sigma','held_out_samples','before_rmse','predicted_rmse','max_guard_response','max_delta','support_pixels','out_of_range_channels'))
  for k,sl,d,ss in fields(ref,base):
   nz=abs(d)>1e-7
   assert not ((owner[sl]|guards[sl])&nz).any()
   if k=='D5p':
    assert not (nz&((X[sl]<=1251)|(X[sl]>=1264))).any()
   owner[sl]|=nz
   patch=rgb[sl]
   bad=((d[:,:,None]<-patch)|(d[:,:,None]>255-patch)).sum()
   for s,n,b0,b1,guard in ss:
    w.writerow((k,s,n,round(float(b0),4),round(float(b1),4),round(float(guard),4),round(float(abs(d).max()),4),int(nz.sum()),int(bad)))
if __name__=='__main__':main()
