"""Audit where A4 actually splits before the lower seam."""
import argparse,csv
from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.signal import find_peaks
from lote_planos_1015 import registered,lum,asim

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('original','retained','candidate','csv','plate'):
        p.add_argument(n)
    a=p.parse_args()
    ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
    assert all(v.shape==(259,434,3) for v in ims)
    l,t,r,b,s=1094,318,1129,352,6
    w=(r-l)*s; h=(b-t)*s
    o=Image.new('RGB',(3*w,2*h+54),'#f4ede3')
    d=ImageDraw.Draw(o)
    d.text((4,2*h+38),'Cyan: competing pair, gap 3-7 px; gold: strongest remaining edge.',fill='black')
    with open(a.csv,'w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(('image','sigma','y','x','positive_slope','pair'))
        for j,(im,tag) in enumerate(zip(ims,('ref','992','1043'))):
            dx=j*w
            tile=asim(im[t-175:b-175,l-876:r-876]).resize((w,h),Image.Resampling.NEAREST)
            d.text((dx+3,3),tag,fill='black')
            o.paste(tile,(dx,20));o.paste(tile,(dx,h+31))
            for sigma in (.65,1.15,1.65):
                z=gaussian_filter(lum(im),sigma)
                for y in range(t,b):
                    g=np.diff(z[y-175,l-876:r+1-876])
                    ix=find_peaks(g,height=4)[0]
                    # Require two strong peaks of comparable strength in the
                    # visible contact band; exclude isolated skin marks far right.
                    peaks=[i for i in ix if 1107<=l+i+.5<=1122]
                    pair=set()
                    if y>=333:
                        for k in peaks:
                            for q in peaks:
                                if 3<=q-k<=7 and min(g[k],g[q])>=6 and min(g[k],g[q])/max(g[k],g[q])>=.55:
                                    pair.update((k,q))
                    for k in ix:
                        out.writerow((tag,sigma,y,l+k+.5,round(float(g[k]),3),int(k in pair)))
                        if sigma==1.15 and (k in pair or k==max(ix,key=lambda i:g[i])):
                            x=dx+s*(k+.5);py=h+31+s*(y-t)+3
                            d.ellipse((x-2,py-2,x+2,py+2),fill='#13ffff' if k in pair else '#ffba28')
    o.save(a.plate,quality=94)

if __name__=='__main__':
    main()
