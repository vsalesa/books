"""One-dimensional proof for complete A4 profile replacement. Does not render a trial."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.interpolate import CubicHermiteSpline
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

# Measured reference rise, plus untreated rows above/below to test the limits.
STATIONS={333:None,335:None,337:1115.5,339:1119.5,341:1119.5,342:1119.5,
          344:1119.5,346:1120.5,348:None,350:None}
X=np.arange(1099,1136)
L,R=1106,1126
SIGMAS=(.8,1.4)

def model(v,center):
    """Match both fixed endpoints and their incoming/outgoing finite slopes."""
    a,b=v[L-X[0]],v[R-X[0]]
    left=a-v[L-1-X[0]]
    right=v[R+1-X[0]]-b
    if not b>a or not L+3<center<R-3:
        raise ValueError('invalid anchors')
    x=[L,center-2.5,center+2.5,R]
    y=[a,a+.11*(b-a),a+.89*(b-a),b]
    # No clamp hidden: reject unsupported joining slopes instead of inventing new tangents.
    sec=np.diff(y)/np.diff(x)
    middle=2*min(sec)
    tangents=[left,middle,middle,right]
    if min(tangents[0],tangents[-1])<0 or max(left/sec[0],right/sec[-1])>2.5:
        raise ValueError('incompatible joins')
    f=CubicHermiteSpline(x,y,tangents)
    dense=np.linspace(L,R,401)
    if f.derivative()(dense).min() < -1e-8:
        raise ValueError('nonmonotone inside')
    p=v.copy()
    inside=(X>L)&(X<R)
    p[inside]=f(X[inside])
    assert np.array_equal(v[~inside],p[~inside])
    return p

def collared(v,center):
    """Preserve boundary slope in receiver collars, enforce order only in the core."""
    a,b=v[L-X[0]],v[R-X[0]]
    left=a-v[L-1-X[0]]
    right=v[R+1-X[0]]-b
    u,w=L+3,R-3
    if not u+1<center<w-1:
        raise ValueError('collars_touch_core')
    a1,b1=a+left*1.1,b-right*1.1
    if a1>=b1: raise ValueError('reversed_core')
    # Outer collars retain the true material tangent but cannot introduce a new peak in the core.
    from scipy.special import expit
    q=np.linspace(u,w,201)
    g=expit((q-center)/1.15)
    g=(g-g[0])/(g[-1]-g[0])
    g=g*g*(3-2*g)
    core=np.interp(X,q,a1+(b1-a1)*g)
    left_f=CubicHermiteSpline([L,u],[a,a1],[left,0])
    right_f=CubicHermiteSpline([w,R],[b1,b],[0,right])
    result=np.where((X>=u)&(X<=w),core,v)
    for lower,upper,fn in [(L,u,left_f),(w,R,right_f)]:
        m=(X>lower)&(X<upper)
        result[m]=fn(X[m])
    outside=(X<=L)|(X>=R)
    assert np.array_equal(result[outside],v[outside])
    mids=(X>=u)&(X<=w)
    assert np.diff(result[mids]).min()>=-1e-8
    return result

def examine(v,sigma):
    g=np.diff(gaussian_filter1d(v,sigma)); p=X[:-1]+.5
    old=(p>=1109)&(p<=1115);target=(p>=1117)&(p<=1122)
    inner=(p>1106)&(p<1126)
    return (p[np.argmax(np.where(inner,g,-np.inf))],
            np.maximum(g[old],0).sum(),np.maximum(g[target],0).sum(),
            np.maximum(-g[inner],0).sum())

def run(original,retained,trial,out):
    inputs=[lum(registered(original))]
    inputs.extend(lum(np.asarray(Image.open(p).convert('RGB'),float)) for p in (retained,trial))
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['y','frame','sigma','status','peak_x','old_mass','target_mass','reverse_mass'])
        for y,center in STATIONS.items():
            windows=[np.median(a[y-176:y-173,X-876],axis=0) for a in inputs]
            v=windows[1]
            status='no_anchor'
            if center is not None:
                try:
                    windows.append(model(v,center))
                    status='anchored'
                except ValueError as e:
                    status=str(e).replace(' ','_')
            if len(windows)==3 and center is not None:
                try:
                    windows.append(collared(v,center))
                    status+='__collar_valid'
                except ValueError as e:
                    status+='__'+str(e)
            for name,p in zip(('ref','992','1037','profile_only'),windows):
                for s in SIGMAS:
                    w.writerow([y,name,s,status,*[f'{z:.3f}' for z in examine(p,s)]])
if __name__=='__main__':run(*sys.argv[1:])
