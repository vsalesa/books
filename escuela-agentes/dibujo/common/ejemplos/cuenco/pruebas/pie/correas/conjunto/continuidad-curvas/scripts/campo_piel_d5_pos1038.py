"""D5 skin-plane correction with a hard lateral seam and no shadow edits."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.optimize import LinearConstraint, minimize
from limites_doble_pendiente_pos1038 import XS,YS,ROWS,metrics
from lote_planos_1015 import ease,lum,registered

def solve(r,b):
    if np.array_equal(r,b):
        return np.zeros_like(b)
    x,y=np.meshgrid(XS,YS)
    support=(x>1255)&(x<1264)&(y>263)&(y<274)
    end=ease((274-.17*(x-1259)-y)/2)
    S=np.stack([ease(1-abs(x-c)/3.1)*ease(1-abs(y-h)/2.8)*support*end
                for c in (1257,1259,1261,1263) for h in (266,268,270,272)])
    def features(v):
        return np.concatenate([(metrics(v,s)*np.array([.32,1.3,1.7])[:,None])[:,[1,3,5,7]].ravel()
                               for s in (.65,.8,1.4)])
    W=np.column_stack([features(v) for v in S])
    off=features(b-r)
    def loss(a):
        err=W@a+off
        return float(np.mean(err**2)+.002*a@a)
    def jac(a):
        err=W@a+off
        return 2*W.T@err/err.size+.004*a
    def guards(v):
        # The former fit failed the y270 slope at fine scale and hardened
        # the shadow boundary. Make both explicit rather than trusting a mean.
        m=[metrics(v,s) for s in (.65,.8,1.4)]
        return np.r_[[v[1,5] for v in m],[v[2,5] for v in m],[v[1,6] for v in m]]
    G=np.column_stack([guards(v) for v in S])
    goal=guards(r)-guards(b)
    slack=np.r_[np.full(3,.8),np.full(3,1.2),np.full(3,.8)]
    q=minimize(loss,np.zeros(len(S)),jac=jac,method="SLSQP",
               bounds=[(-15,36)]*len(S),constraints=[LinearConstraint(G,goal-slack,goal+slack)],
               options={"ftol":1e-8,"maxiter":300})
    if not q.success or np.max(abs(G@q.x-goal)-slack)>1e-6:
        raise RuntimeError(q.message)
    d=np.tensordot(q.x,S,axes=1)
    assert not d[~support].any()
    return d

def run(original,retained,report):
    window=np.ix_(YS-175,XS-876)
    rgb=np.asarray(Image.open(retained).convert("RGB"),float)[window]
    b=lum(rgb); r=lum(registered(original))[window]
    d=solve(r,b)
    assert not solve(b,b).any()
    pix=np.rint(rgb+d[:,:,None])
    assert pix.min()>=0 and pix.max()<=255
    assert np.array_equal(pix[:,XS>=1264],rgb[:,XS>=1264])
    assert np.array_equal(pix[YS<=263],rgb[YS<=263])
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("sigma","y","skin_tone_ref","skin_tone_992","skin_tone_model","long_ref",
                    "long_992","long_model","cross_ref","cross_992","cross_model"))
        for s in (.65,.72,.8,1.4,1.65):
            stack=np.stack([metrics(k,s) for k in (r,b,lum(pix))],axis=1)
            for i,y in enumerate(ROWS):
                w.writerow((s,y,*np.round(stack[:,:,i].ravel(),4)))
if __name__=="__main__":
    run(*sys.argv[1:])
