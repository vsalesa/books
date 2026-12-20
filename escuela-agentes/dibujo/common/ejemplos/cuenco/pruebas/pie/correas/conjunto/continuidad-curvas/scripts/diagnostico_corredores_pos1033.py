"""Find continuous signed luminance transitions, not physical widths."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered

def track(a, xs, lo,hi,sign,sigma):
    p=a[lo-175:hi+1-175, xs-876].T
    return track_profiles(p,lo,hi,sign,sigma)

def track_profiles(p,lo,hi,sign,sigma):
    signed=sign*np.diff(gaussian_filter1d(p,sigma,axis=1),axis=1)
    y=np.arange(lo,hi)+.5
    dist=abs(y[:,None]-y[None,:])
    # Choose one connected path, no jumps over two pixels between columns.
    step=np.where(dist<=2,1.8*dist,np.inf)
    score=signed[0].copy()
    prev=[]
    for row in signed[1:]:
        c=score[:,None]-step
        prev.append(c.argmax(axis=0))
        score=c.max(axis=0)+row
    path=[int(score.argmax())]
    for v in reversed(prev):path.append(int(v[path[-1]]))
    path=np.array(path[::-1])
    return y[path],signed[np.arange(len(p)),path]

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1033':np.array(Image.open(trial).convert('RGB'),float)}
    windows=[('A1',np.arange(1019,1041),280,296,1),
             ('D4_return',np.arange(1236,1247),351,363,-1),
             ('D4_false_rise',np.arange(1236,1247),351,363,1)]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','sigma','x','y_at','signed_step'])
        for name,img in inputs.items():
            a=lum(img)
            for zone,xs,lo,hi,sign in windows:
                for s in [.6,1.,1.4]:
                    y,v=track(a,xs,lo,hi,sign,s)
                    for x,location,step in zip(xs,y,v):
                        w.writerow([zone,name,s,x,location,round(sign*step,3)])
if __name__=='__main__':run(*sys.argv[1:])
