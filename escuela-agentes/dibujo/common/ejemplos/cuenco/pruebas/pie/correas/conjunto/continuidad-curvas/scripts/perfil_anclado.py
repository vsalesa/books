"""One transition between fixed samples, with separate joining collars."""
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.special import expit

def collared_profile(p,v,left,right,center,*,collar=3,width=1.15,sign=1,guard=1.0):
    p=np.asarray(p); v=np.asarray(v,dtype=float)
    if p.ndim!=1 or p.shape!=v.shape or not np.all(np.diff(p)==1):
        raise ValueError('unit_grid_required')
    u,w=left+collar,right-collar
    if not u+guard<center<w-guard:
        raise ValueError('collars_touch_core')
    il,ir=int(left-p[0]),int(right-p[0])
    if not 0<il<ir<len(p)-1:
        raise ValueError('missing_neighbors')
    a,b=v[il],v[ir]
    dl,dr=a-v[il-1],v[ir+1]-b
    a1,b1=a+1.1*dl,b-1.1*dr
    if sign*(b1-a1)<=0:
        raise ValueError('reversed_core')
    q=np.linspace(u,w,201)
    g=expit((q-center)/width)
    g=(g-g[0])/(g[-1]-g[0])
    g=g*g*(3-2*g)
    core=np.interp(p,q,a1+(b1-a1)*g)
    result=np.where((p>=u)&(p<=w),core,v)
    for lower,upper,fn in [(left,u,CubicHermiteSpline([left,u],[a,a1],[dl,0])),
                           (w,right,CubicHermiteSpline([w,right],[b1,b],[0,dr]))]:
        m=(p>lower)&(p<upper)
        result[m]=fn(p[m])
    assert np.array_equal(result[(p<=left)|(p>=right)],v[(p<=left)|(p>=right)])
    assert np.all(sign*np.diff(result[(p>=u)&(p<=w)])>=-1e-8)
    return result
