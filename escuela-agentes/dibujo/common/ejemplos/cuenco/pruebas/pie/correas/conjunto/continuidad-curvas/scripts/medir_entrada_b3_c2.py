from medir_anclas_1016 import *
a=[registered('original.png'),*[np.asarray(Image.open(f).convert('RGB')) for f in ('base.png','trial.png')]]
cfg=[
('B3',list(range(1134,1160,3)),(314,338),1),
('B3post',list(range(1158,1175,3)),(328,348),1),
('C2',list(range(1216,1231,2)),(230,241),-1),
('C2-return',list(range(1216,1231,2)),(240,247),1)]
for n,c,b,s in cfg:
 print(n,c)
 for im in a:
  z=lum(im)
  p,v=measure(z,0,c,b,s,1.2)
  u=np.array([measure(z,0,c,b,s,k)[0] for k in (.85,1.65)])
  print(' '.join(f'{x}:{y:.1f}'+('*' if k else '') for x,y,k in zip(p,v,np.ptp(u,axis=0)>1)))
