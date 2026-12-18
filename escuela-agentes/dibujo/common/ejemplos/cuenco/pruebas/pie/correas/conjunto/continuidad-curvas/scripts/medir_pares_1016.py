from medir_anclas_1016 import *
items=[
('A3-1',1,range(328,361,4),(1052,1068),-1),('A3-2',1,range(328,361,4),(1064,1074),1),
('B1-1',0,range(1109,1128,3),(302,316),-1),('B1-2',0,range(1109,1128,3),(309,324),1),
('B4-1',0,range(1192,1217,4),(343,357),1),('B4-2',0,range(1192,1217,4),(354,366),-1),
('C3-1',1,range(225,243,2),(1231,1240),1),('C3-2',1,range(225,243,2),(1235,1247),-1)]
for name,axis,c,b,s in items:
 print(name,list(c))
 for im in [registered('original.png'),*[np.array(Image.open(f).convert('RGB')) for f in ('base.png','trial.png')]]:
  z=lum(im);p,v=measure(z,axis,c,b,s,1.2)
  u=np.array([measure(z,axis,c,b,s,k)[0] for k in (.85,1.65)])
  print(' '.join(f'{x}:{y:.1f}'+('*' if k else '') for x,y,k in zip(p,v,np.ptp(u,axis=0)>1)))
