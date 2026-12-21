"""Numerical preflight only: bounded luma fields; no image output."""
import argparse,csv
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.optimize import lsq_linear
from lote_planos_1015 import lum,registered

# Bounds x inclusive/exclusive, longitudinal y anchors, signed-gradient test window
# relative to the anchor, editable cross band. Preserve actual limits by design.
PLANS={
 'A5':((1121,1142),([1124,1127,1130,1133,1136,1139],[373,371.5,371,368.5,367,365.5]),(-4,3),(-7,5),377),
 'B3':((1129,1141),([1131,1134,1137,1140],[313,315,316,318]),(-3,2),(-6,4),322),
 'C2':((1211,1231),([1213,1216,1218,1220,1224,1228,1230],[232,233,235,235,236,237,237]),(-2,1),(-6,4),240),
 'D4':((1234,1250),([1236,1239,1242,1245,1248],[335.5,334.5,334.5,333.5,333.5]),(-2,2),(-5,5),340),
}

def bump(t):
 return np.maximum(1-t*t,0)**3
def model(k, ref, bas, *, plans=PLANS, origin=(876,175)):
 (l,r),(xs,ys),(q0,q1),(u,v),cap=plans[k]
 ym=int(min(ys)+u)-7; yp=int(max(ys)+v)+8
 xm=l-6; xp=r+6
 x=np.arange(xm,xp); y=np.arange(ym,yp)
 yc=np.interp(x,xs,ys)
 dy=y[:,None]-yc
 # Smooth taper along the strip; overlapping centers do not create isolated impulses.
 centers=np.linspace(l+2,r-2,4)
 wi=(r-l)*.4
 dots=np.stack([bump((x-z)/wi) for z in centers])
 dots/=np.maximum(dots.sum(axis=0),1e-12)
 span=np.minimum(np.clip((x-l)/5,0,1),np.clip((r-x)/5,0,1))
 span=span*span*(3-2*span)
 cross=bump((dy-(u+v)/2)/((v-u)/2))
 cross*=np.clip((cap-y[:,None])/2,0,1)
 basis=np.stack([(a*span)[None,:]*cross*bump((dy-z)/2.8)
                 for a in dots for z in range(u+1,v,2)],axis=-1)
 basis/=np.maximum(basis.sum(axis=-1,keepdims=True),1.)
 mask=basis.any(axis=-1)
 assert not mask[y>=cap].any() and not mask[:,(x<=l)|(x>=r)].any()
 ox,oy=origin
 sl=np.s_[ym-oy:yp-oy,xm-ox:xp-ox]
 b=bas[sl]; rr=ref[sl]
 face=(dy[:-1]+.5>=q0)&(dy[:-1]+.5<=q1)
 core=(x>=l+2)&(x<=r-2)
 held=(x%2==1)&core
 train=(x%2==0)&core
 guard=(dy[:-1]+.5>=v)&(dy[:-1]+.5<=v+3)&core
 guard|=((dy[:-1]+.5<=u)&(dy[:-1]+.5>=u-3)&core)
 def grad(z,s):
  ndim=z.ndim
  return np.diff(gaussian_filter(z,(s,s)+(0,)*(ndim-2)),axis=0)
 mats=[];rhs=[]
 for s in (.85,1.35):
  grid=grad(basis,s)
  residual=grad(rr,s)-grad(b,s)
  mats.extend((grid[face&train],2*grid[guard]))
  rhs.extend((residual[face&train],np.zeros(guard.sum())))
 ends=(x[:-1]<l+4)|(x[:-1]>=r-4)
 end_grid=np.diff(basis,axis=1)[:,ends].reshape(-1,basis.shape[-1])
 mats.extend((.20*basis[mask],.4*np.eye(basis.shape[-1]),1.25*end_grid))
 rhs.extend((np.zeros(mask.sum()),np.zeros(basis.shape[-1]),np.zeros(len(end_grid))))
 beta=lsq_linear(np.vstack(mats),np.concatenate(rhs),bounds=(-30,30),tol=1e-10).x
 delta=basis@beta
 assert np.isfinite(delta).all() and np.abs(delta).max()<=30+1e-7
 stats=[]
 for s in (.65,1.15,1.65):
  residual=grad(rr,s)-grad(b,s)
  response=grad(delta,s)
  use=face&held
  def rmse(z):return np.sqrt(np.mean(z**2))
  stats.append((s,int(use.sum()),rmse(residual[use]),rmse((residual-response)[use]),
                float(np.max(np.abs(response[guard])))))
 return sl,delta,stats
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ('original','candidate','csv'):p.add_argument(name)
 a=p.parse_args()
 r=lum(registered(a.original))
 rgb=np.asarray(Image.open(a.candidate).convert('RGB'),float)
 b=lum(rgb)
 owner=np.zeros_like(b,dtype=bool)
 with open(a.csv,'w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(('id','sigma','held_out_samples','before_rmse','predicted_rmse','max_guard_response','max_delta','support_pixels','out_of_range_channels','max_end_longitudinal_step'))
  for k in PLANS:
   sl,d,ss=model(k,r,b)
   nz=np.abs(d)>1e-7
   assert not (owner[sl]&nz).any()
   owner[sl]|=nz
   patch=rgb[sl]
   bad=((d[:,:,None]<-patch)|(d[:,:,None]>255-patch)).sum()
   l,right=PLANS[k][0]
   x_origin=l-6
   dx=np.diff(d,axis=1)
   ix=np.arange(dx.shape[1])+x_origin
   ends=(ix<l+3)|(ix>=right-3)
   max_end=np.max(abs(dx[:,ends]))
   for s,n,b0,b1,guard in ss:
    w.writerow((k,s,n,round(float(b0),4),round(float(b1),4),round(float(guard),4),round(float(abs(d).max()),4),int(nz.sum()),int(bad),round(float(max_end),4)))
if __name__=='__main__': main()
