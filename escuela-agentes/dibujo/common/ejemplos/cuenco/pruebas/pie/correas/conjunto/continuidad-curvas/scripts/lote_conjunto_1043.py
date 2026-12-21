"""One render for the ten disjoint, previously mapped 1043 luminance bands."""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image
from lote_planos_1015 import registered,asim,lum,X,Y
from lote_siluetas_1017 import sheet
from verificar_controles_pos1035 import MASKS,audit
from preparacion_remates_pos1042 import fields

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','retained','candidate','out'):p.add_argument(name,type=Path)
 a=p.parse_args()
 assert not a.out.exists()
 r=registered(a.original)
 keep,b=[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
 assert r.shape==keep.shape==b.shape==(259,434,3)
 owner=np.zeros(b.shape[:2],dtype=bool)
 v=b.copy(); rec=[]; boxes=[]
 for i,(k,sl,d,ss) in enumerate(fields(lum(r),lum(b)),1):
  mask=abs(d)>1e-7
  assert not (owner[sl]&mask).any()
  assert all(q[3]<q[2] for q in ss)
  owner[sl]|=mask
  v[sl]+=d[:,:,None]
  changed=np.any(np.rint(v[sl])!=b[sl],axis=-1)&mask
  yy,xx=np.where(mask)
  l,rr=xx.min()+sl[1].start+876,xx.max()+sl[1].start+876
  t,z=yy.min()+sl[0].start+175,yy.max()+sl[0].start+175
  boxes.append((f'{i:02} {k}',int(l)-5,int(t)-5,int(rr)+6,int(z)+6))
  rec.append((f'{i:02}',k,int(changed.sum())))
 assert len(rec)==10 and all(n>0 for _,_,n in rec)
 assert np.min(v)>=0 and np.max(v)<=255
 pix=np.rint(v); fresh=np.any(pix!=b,axis=-1)
 assert fresh.sum()==sum(n for *_,n in rec)
 guards={**MASKS,'A4_exit':(X>=1104)&(X<=1129)&(Y>=350)&(Y<=353),
         'C4_outer_top':(X>=1267)&(Y>=180)&(Y<=204),
         'A5_support':(X>=1142)&(X<=1149)&(Y>=373)&(Y<=377),
         'D4_distal_from_1042':(X>=1250)&(X<=1255)&(Y>=339)&(Y<=355)}
 assert not any((fresh&m).any() for m in guards.values())
 controls=list(audit(keep,[('CONJUNTO_1043_ESTUDIO',pix)]))
 assert all(q[2]=='clear' for q in controls),controls
 controls.extend(('CONJUNTO_1043_ESTUDIO',k,'clear',0,'changed pixels versus 1042') for k in guards if k not in MASKS)
 a.out.mkdir()
 for name,rows,header in (
   ('controles_1043.csv',controls,('trial','control','result','value','measure')),
   ('campos_1043.csv',rec,('map','id','changed_pixels')),
 ):
  with (a.out/name).open('w',newline='') as f:
   w=csv.writer(f,lineterminator='\n');w.writerow(header);w.writerows(rows)
 red=.42*b+.58*255
 red[fresh]=[211,38,34]
 asim(pix).save(a.out/'CONJUNTO_1043_ESTUDIO.png',optimize=True)
 sheet(a.out/'CONJUNTO_1043_PIE.jpg',(r,keep,pix,red,(r+pix)*.5),[('PIE COMPLETO',876,175,1310,434)],1,
       ('ORIGINAL','992 RETENIDA','1043 CANDIDATA','ROJO vs 1042','SUPERPOSICION 50%'))
 sheet(a.out/'CONJUNTO_1043_RECORTES.jpg',(r,b,pix,red,(r+pix)*.5),boxes,4,
       ('ORIGINAL','1042 ANTERIOR','1043 CANDIDATA','ROJO vs 1042','SUPERPOSICION 50%'))
 print(f'{fresh.sum()} changed pixels, {len(rec)} zones, {len(controls)} protected controls')
if __name__=='__main__':main()
