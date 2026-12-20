"""Measure coupled cord axes and relative sole contact without editing pixels."""
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered
from diagnostico_corredores_pos1033 import track

def cord(a,sigma):
    # Find the two dark axes together so they cannot swap order or collide.
    ys=np.arange(246,271);xs=np.arange(1225,1248)
    rows=gaussian_filter1d(a[ys-175,:][:,xs-876],sigma,axis=1)
    pairs=np.array([(i,j) for i in range(len(xs)) for j in range(i+6,min(i+14,len(xs)))])
    near=np.abs(pairs[:,None]-pairs[None,:])
    cost=np.where(near.max(axis=2)<=2,7.*near.sum(axis=2),np.inf)
    signal=-(rows[:,pairs[:,0]]+rows[:,pairs[:,1]])
    score=signal[0]
    prev=[]
    for row in signal[1:]:
        c=score[:,None]-cost
        prev.append(c.argmax(axis=0));score=c.max(axis=0)+row
    best=[int(score.argmax())]
    for v in reversed(prev):best.append(int(v[best[-1]]))
    axes=xs[pairs[best[::-1]]]
    return ys,axes

def run(original,retained,trial,out):
    inputs={'reference':registered(original),'992':np.array(Image.open(retained).convert('RGB'),float),
            '1034':np.array(Image.open(trial).convert('RGB'),float)}
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['zone','source','station','sigma','measure1','measure2','measure3','measure4'])
        for name,img in inputs.items():
            a=lum(img)
            for s in (.6,1.,1.4):
                ys,axes=cord(a,s)
                for y,(l,r) in zip(ys,axes):w.writerow(['C2',name,y,s,l,r,r-l,(r+l)/2])
                xs=np.arange(1231,1265)
                # Take contact-relative differences to avoid copying absolute background tone.
                lo,hi=(335,360) if name=='reference' else (326,350)
                yy,step=track(a,xs,lo,hi,1,s)
                for x,y,g in zip(xs,yy,step):
                    k=int(y)-175
                    p=a[k-4:k+12,x-876]
                    vals=[y,g,np.median(p[1:4])-np.median(p[5:8]),np.median(p[8:11])-np.median(p[12:15])]
                    w.writerow(['D4',name,x,s,*[round(float(z),3) for z in vals]])
if __name__=='__main__':run(*sys.argv[1:])
