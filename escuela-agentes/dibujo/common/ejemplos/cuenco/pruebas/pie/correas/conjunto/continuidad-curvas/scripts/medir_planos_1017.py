"""Measure receiving planes outside a paired silhouette; no painting."""
from lote_planos_1015 import *
a=[registered('original.png'),*[np.array(Image.open(f).convert('RGB')) for f in ('base.png','trial.png')]]
cfg=[
('C4',1,[(213,1278),(217,1276),(221,1273),(225,1273),(227,1274)]),
('D1',1,[(236,1278),(240,1280),(246,1282),(250,1281),(254,1281)]),
('D2',1,[(266,1291),(274,1293),(282,1295),(288,1296),(292,1295)]),
('B4',0,[(1196,350),(1200,347),(1204,348),(1208,347),(1212,347)]),
]
bands=[(-9,-5),(-4,-1),(2,5),(5,9),(10,14)]
for name,axis,centers in cfg:
 print(name)
 for u,v in centers:
  vals=[]
  for im in a:
   z=lum(im)
   plane=z[u-175-1:u-175+2,:] if axis else z[:,u-876-1:u-876+2].T
   off=876 if axis else 175
   vals.append([round(float(np.median(plane[:,v+lo-off:v+hi-off])),1) for lo,hi in bands])
  print(u,v,*vals)
