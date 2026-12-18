"""Measure fixed adjacent faces and valleys after 1017; do not modify an image."""
from lote_planos_1015 import Image,np,registered,lum
assets=[registered('original.png'),*[np.asarray(Image.open(f).convert('RGB')) for f in ('base.png','trial.png')]]
cfg=[
('A1',0,[(994,[(-6,-2),(2,5),(10,15)],290),(1006,[(-6,-2),(2,5),(10,15)],290),(1018,[(-6,-2),(2,5),(10,15)],290),(1026,[(-6,-2),(2,5),(10,15)],291)]),
('A3',1,[(334,[(-6,-2),(1,4),(7,10)],1061),(342,[(-6,-2),(1,4),(7,10)],1063),(350,[(-6,-2),(1,4),(7,10)],1064),(358,[(-6,-2),(1,4),(7,10)],1065)]),
('B1',0,[(1112,[(-9,-5),(-1,3),(8,12)],307),(1116,[(-9,-5),(-1,3),(8,12)],309),(1120,[(-9,-5),(-1,3),(8,12)],310),(1125,[(-9,-5),(-1,3),(8,12)],311)]),
('C3',1,[(228,[(0,3),(5,8),(10,14)],1236),(231,[(0,3),(5,8),(10,14)],1234),(233,[(0,3),(5,8),(10,14)],1233),(239,[(0,3),(5,8),(10,14)],1235)]),
]
for zone,axis,probes in cfg:
 print(zone)
 for u,boxes,v in probes:
  vals=[]
  for im in assets:
   z=lum(im);p=z[u-175-1:u-175+2] if axis else z[:,u-876-1:u-876+2].T;o=876 if axis else 175
   vals.append([round(float(np.median(p[:,v+l-o:v+r-o])),1) for l,r in boxes])
  print(u,v,*vals)
