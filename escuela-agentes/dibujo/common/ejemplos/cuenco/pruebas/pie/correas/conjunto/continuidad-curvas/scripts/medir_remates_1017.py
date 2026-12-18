"""Read-only median checks on the receiving planes of A5/C2/D4."""
from lote_planos_1015 import Image,np,registered,lum
assets=[registered('original.png'),*[np.asarray(Image.open(f).convert('RGB')) for f in ('base.png','trial.png')]]
cfg=[
('A5',[1060,1064,1068,1072,1076],[(384,388),(389,393),(395,398),(399,403)]),
('C2',[1217,1220,1223,1226,1228],[(226,230),(231,234),(237,240),(243,246)]),
('D4',[1249,1253,1257,1261,1265],[(322,326),(329,332),(333,337),(340,343),(348,352)]),
]
for n,columns,bands in cfg:
 print(n,bands)
 for x in columns:
  print(x,*[[round(float(np.median(lum(im)[a-175:b-175,x-877:x-874])),1) for a,b in bands] for im in assets])
