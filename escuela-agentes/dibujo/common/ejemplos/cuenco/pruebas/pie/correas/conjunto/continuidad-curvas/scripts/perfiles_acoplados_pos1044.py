"""Numerical preflight: paired relief gradients, anchored to unchanged silhouettes."""
import argparse,csv
from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.optimize import lsq_linear
from lote_planos_1015 import registered,lum,ease,X,Y

TRAIN=(.8,1.4)
HOLD=(.65,1.15,1.65)
GOALS={
 'B3':{'span':(1129,1142),'xs':np.arange(1130,1142),
       'windows':((316,324),(315,323)),
       'radii':(3.4,3.8),'centers':(8.9,5.1),'peaks':((-10,-7,1),(-7,-3,-1))},
 'C1':{'span':(1194,1209),'xs':np.arange(1196,1207),
       'windows':((228,234),(227,232)),
       'radii':(3.3,2.1),'centers':(7.5,3.0),'peaks':((-10,-6,1),(-5,-2,-1))},
}
def blob(v,r):
    return np.maximum(0,1-(v/r)**2)**2

def edges(v,xs,win):
    z=gaussian_filter(v,1.15)
    y0,y1=win
    g=np.diff(z[y0-175:y1+2-175,xs-876],axis=0)
    i=np.argmax(g,axis=0)
    return y0+i+.5,np.max(g,axis=0)

def grad(v,s,xs,edge,offsets):
    g=np.diff(gaussian_filter(v,s),axis=0)
    xx=np.broadcast_to(xs[None,:]-876,(len(offsets),len(xs)))
    yy=edge[None,:]+offsets[:,None]-175.5
    return map_coordinates(g,(yy,xx),order=1,mode='nearest',prefilter=False)

def masks(spec,xs,edges_base):
    lo,hi=spec['span']
    # Preserve the last two full pixels above the dominant edge and the
    # outline itself. Taper along the strap, including at the open ends.
    follow=np.interp(X[0],xs,edges_base)[None,:]
    support=ease((X-lo)/3)*ease((hi-X)/3)*ease((follow-Y-2)/2)
    a,b=spec['centers'];ra,rb=spec['radii']
    return np.stack((support*blob(Y-(follow-a),ra),-support*blob(Y-(follow-b),rb)))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('original','base','trial','csv'):
        p.add_argument(n)
    a=p.parse_args()
    ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.base,a.trial)]
    assert all(v.shape==(259,434,3) for v in ims)
    r,b,q=map(lum,ims)
    offsets=np.arange(-12.,0)
    with open(a.csv,'w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(('id','sigma','odd_columns','source','rise_amp','fall_amp','rmse',
                      'rise_ge4','fall_ge4','both_ge4','n','edge_protected'))
        for k,spec in GOALS.items():
            xs=spec['xs']
            er,ar=edges(r,xs,spec['windows'][0]);eb,ab=edges(b,xs,spec['windows'][1])
            assert min(ar)>4 and min(ab)>4
            basis=masks(spec,xs,eb)
            axis=np.interp(X[0],xs,eb)[None,:]
            assert not basis[:,(Y>=axis-2)].any()
            # Match signed internal structure. The reference supplies statistics,
            # never pixels; edge strength scales the target to the local medium.
            factor=np.clip(np.median(ab/ar),.8,1.1)
            train=xs%2==0;held=~train
            model_rows=[];target=[]
            for s in TRAIN:
                gref=grad(r,s,xs,er,offsets)*factor
                gb=grad(b,s,xs,eb,offsets)
                gbasis=np.stack([grad(z,s,xs,eb,offsets) for z in basis],axis=-1)
                sl=slice(0,10)
                model_rows.append(gbasis[sl][:,train].reshape(-1,2))
                target.append((gref-gb)[sl][:,train].ravel())
            A=np.vstack([*model_rows,np.eye(2)*.7])
            y=np.r_[*target,0.,0.]
            fit=lsq_linear(A,y,bounds=(0,30))
            assert fit.success
            assert np.allclose(lsq_linear(A,np.zeros_like(y),bounds=(0,30)).x,0.,atol=.001)
            v=b+np.tensordot(fit.x,basis,axes=1)
            assert np.array_equal(v[Y>=axis-2],b[Y>=axis-2])
            for s in HOLD:
                gref=grad(r,s,xs,er,offsets)
                target=gref*factor
                for name,gg in [('ref',gref),('992',grad(b,s,xs,eb,offsets)),('1044',grad(q,s,xs,eb,offsets)),('numeric_only',grad(v,s,xs,eb,offsets))]:
                    peaks=[]
                    for lo,hi,sign in spec['peaks']:
                        ok=(offsets>=lo)&(offsets<=hi)
                        peaks.append(np.max(gg[np.ix_(ok,held)]*sign,axis=0)>=4)
                    rmse=np.sqrt(np.mean((gg[:10,held]-target[:10,held])**2))
                    out.writerow((k,s,1,name,*[round(float(z),3) for z in (fit.x if name=='numeric_only' else [0,0])],
                                   round(float(rmse),3),*(int(z.sum()) for z in peaks),int((peaks[0]&peaks[1]).sum()),int(held.sum()),int(name=='numeric_only')))
if __name__=='__main__':main()
