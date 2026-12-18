"""Read-only continuous edge tracing with cross-axis smoothing and held-out sections."""
import sys
from lote_planos_1015 import Image, np, registered, lum, gaussian_filter
from scipy.ndimage import gaussian_filter1d
if len(sys.argv) != 4:
 raise SystemExit('usage: trazar_contornos_1015.py original.png base.png trial.png')
assets=[registered(sys.argv[1]),*(np.asarray(Image.open(p).convert('RGB')) for p in sys.argv[2:])]
def trace(G, along, cross, penalty, step=2):
 n=len(cross); delta=np.abs(cross[:,None]-cross[None,:]); lam=delta*penalty
 lam=np.where(delta>step,1e9,lam)
 v=G[along[0],cross];prev=[]
 for y in along[1:]:
  h=v[:,None]-lam
  prev.append(np.argmax(h,axis=0));v=np.max(h,axis=0)+G[y,cross]
 i=int(np.argmax(v)); out=[cross[i]]
 for z in reversed(prev):i=z[i];out.append(cross[i])
 return np.array(out[::-1])
for s in [.85,1.2,1.65]:
 print('SIG',s)
 for name, axis, yy, xx, sign in [
 ('C4',1,(205,231),(1263,1284),1),
 ('D1',1,(238,257),(1266,1293),1),
 ('A1',0,(990,1023),(285,303),-1)]:
  offa,offc=(175,876) if axis else (876,175)
  lo,hi=np.array(yy)-offa;cross=np.arange(*xx)-offc
  along=np.arange(lo,hi);drop=along[::2];check=along[1::2]
  print(name)
  for im in assets:
   z=lum(im);Yt=gaussian_filter1d(z if axis else z.T,s,axis=1)
   g=sign*np.gradient(Yt,axis=1)
   f=trace(g,along,cross,2.1,2)
   hold=trace(g,drop,cross,2.1,4)
   p=np.interp(check,drop,hold);ns=np.arange(lo,hi,4)
   print([(int(z+offa),int(f[z-lo]+offc)) for z in ns], 'hold delta', np.median(abs(p-f[check-lo])), 'held grad',round(float(np.median(g[check,p.round().astype(int)])),1))
print('Window breaks across rows (mean |vertical derivative|)')
for name,x,y in [('C4',(1273,1280),(204,212,218,225)),('D1',(1279,1285),(238,243,250,255)),('A1',None,None)]:
 if not x:continue
 for im in assets:
  p=gaussian_filter(lum(im),1.2);dy=np.gradient(p,axis=0);
  print(name,[round(float(abs(dy[cy-2-175:cy+3-175,x[0]-876:x[1]-876]).mean()),1) for cy in y])
