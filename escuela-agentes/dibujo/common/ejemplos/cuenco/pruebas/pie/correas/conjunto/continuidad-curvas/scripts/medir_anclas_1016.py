"""Read-only geometry diagnostic on registered images; no pixels are changed."""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import PchipInterpolator
from lote_planos_1015 import registered,lum

regions={
'C4':(1,range(201,232,2),(1264,1290),1),
'D1':(1,range(234,260,2),(1272,1292),1),
'D2':(1,range(260,300,2),(1285,1302),1),
'A1':(0,range(986,1033,2),(284,302),-1),
}
def measure(arr, axis, coords, search, sign, sigma):
    along,cross=(175,876) if axis else (876,175)
    g=sign*np.gradient(gaussian_filter1d(arr if axis else arr.T,sigma,axis=1),axis=1)
    x=np.arange(*search)-cross
    a=g[np.array(list(coords))[:,None]-along,x]
    ids=a.argmax(axis=-1)
    v=a[np.arange(len(ids)),ids]
    return np.array(search[0])+ids,v
def main():
    ims=[registered(sys.argv[1]),*[np.asarray(Image.open(p).convert('RGB')) for p in sys.argv[2:]]]
    for name,(axis,c,search,sign) in regions.items():
        print(name)
        for im in ims:
            pos,val=measure(lum(im),axis,c,search,sign,1.2)
            allpos=np.stack([measure(lum(im),axis,c,search,sign,s)[0] for s in (.85,1.2,1.65)])
            ok=(np.ptp(allpos,axis=0)<=1)
            print(" ".join(f"{p}:{q}:{z:.1f}" for p,q,z,k in zip(c,pos,val,ok) if k))
            if im is ims[0]:
                if name=="C4": ok &= np.array(c)<231
                if name=="D1": ok &= (np.array(c)<=240)|((np.array(c)>=246)&(np.array(c)<=256))
                t=np.array(c)[ok]; u=pos[ok]; keep=np.ones(len(t),bool);keep[1:-1:2]=False
                pred=PchipInterpolator(t[keep],u[keep])(t[~keep]);errors=abs(pred-u[~keep])
                print("HELDOUT",list(zip(t[~keep].tolist(),np.round(errors,2).tolist())),"median",round(float(np.median(errors)),2),"max",round(float(errors.max()),2))
if __name__=='__main__':main()
