"""Measure A4's longitudinal turn, then test a monotone curve without rendering."""
import argparse,csv
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from scipy.optimize import minimize,LinearConstraint,Bounds
from scipy.signal import find_peaks
from lote_planos_1015 import registered,lum,asim

YS=np.arange(318,348)
TAGS=('ref','992','1044')
SCALES=(.65,1.15,1.65)

def tracks(im,tag,scale):
    z=gaussian_filter(lum(im),scale)
    result=[]
    for y in YS:
        lo,hi=(1112,1123) if tag=='ref' else (1096,1124)
        g=np.diff(z[y-175,lo-876:hi+1-876])
        peaks=[i for i in find_peaks(g,height=4)[0]]
        if tag=='ref':
            expected=np.interp(y,[318,324,331,337,347],[1114.5,1116.5,1117.5,1119.5,1120.5])
            i=min(peaks,key=lambda i:abs(i+lo+.5-expected),default=None)
        else:
            i=max(peaks,key=lambda i:g[i],default=None)
        if i is None:
            result.append(np.nan)
            continue
        denom=g[i-1]-2*g[i]+g[i+1]
        sub=np.clip(.5*(g[i-1]-g[i+1])/denom,-.5,.5) if denom < -1e-8 else 0
        result.append(i+lo+.5+sub)
    return np.asarray(result)

def monotone(reference,baseline,qs=1.):
    # Existing y318/y345 exit positions and first differences are held;
    # data at odd y are not used except for the fixed end anchors.
    stop=int(np.where(YS==345)[0][0])+1
    r,b=reference[:stop],baseline[:stop]
    assert np.isfinite(b).all()
    n=len(b)
    dt=np.diff(np.eye(n),axis=0)
    dd=np.diff(dt,axis=0)
    trained=(YS[:n]%2==0)&np.isfinite(r)
    rr=np.where(trained,r,b)
    lo=b-1.0; hi=b+7
    held=[0,1,n-2,n-1]
    lo[held]=hi[held]=b[held]
    assert np.all(np.diff(b)>=-.11)
    def loss(x):
        return np.sum(((x-rr)*trained)**2)+qs*np.sum((dd@x)**2)+.13*np.sum((x-b)**2)
    result=minimize(loss,b,method='SLSQP',bounds=Bounds(lo,hi),
                    constraints=[LinearConstraint(dt,0.,1.35)],
                    options={'maxiter':250,'ftol':1e-9})
    assert result.success,result.message
    t=result.x
    assert np.min(np.diff(t))>-.0001
    return np.r_[t,baseline[stop:]]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('original','retained','candidate','csv','plate'):
        p.add_argument(n)
    a=p.parse_args()
    ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
    assert all(v.shape==(259,434,3) for v in ims)
    positions={(s,k):tracks(im,k,s) for s in SCALES for im,k in zip(ims,TAGS)}
    model=monotone(positions[1.15,'ref'],positions[1.15,'992'])
    with open(a.csv,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(('y','sigma','image','x','dx_next','group'))
        for s in SCALES:
            for k,trace in [(k,positions[s,k]) for k in TAGS]+([('numeric_only',model)] if s==1.15 else []):
                for i,(y,x) in enumerate(zip(YS,trace)):
                    nxt=trace[i+1]-x if i+1<len(trace) else np.nan
                    w.writerow((y,s,k,round(float(x),3) if np.isfinite(x) else '',
                                round(float(nxt),3) if np.isfinite(nxt) else '',
                                'anchor' if y in (318,319,344,345) else ('held' if y%2 else 'train')))
    l,t,r,b,scale=1094,317,1129,348,6
    cols=(r-l)*scale+12
    plate=Image.new('RGB',(3*cols,(b-t)*scale+45),'#f4ede3')
    d=ImageDraw.Draw(plate)
    for j,(im,k) in enumerate(zip(ims,TAGS)):
        ox=6+j*cols
        d.text((ox,5),k,fill='black')
        plate.paste(asim(im[t-175:b-175,l-876:r-876]).resize(((r-l)*scale,(b-t)*scale),Image.Resampling.NEAREST),(ox,22))
        for tr,color in [(positions[1.15,k],'#f4cc30')]+([(model,'#12e2f1')] if k=='992' else []):
            for y,x in zip(YS,tr):
                if np.isfinite(x):
                    xx,yy=ox+(x-l)*scale,22+(y-t)*scale+3
                    d.ellipse((xx-2,yy-2,xx+2,yy+2),fill=color)
    d.text((6,plate.height-18),'Gold: measured edge. Cyan: constrained path, no paint applied.',fill='black')
    plate.save(a.plate,quality=94)
if __name__=='__main__':main()
