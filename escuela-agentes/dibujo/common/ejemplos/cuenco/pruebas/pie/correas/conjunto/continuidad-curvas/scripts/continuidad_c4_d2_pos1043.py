"""Audit the inner return of C4 and the exterior of D2 on separate rows."""
import argparse,csv
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from scipy.signal import find_peaks
from lote_planos_1015 import registered,lum,asim

def features(z,y,lo,hi,sign):
    g=sign*np.diff(z[y-175,lo-876:hi+1-876])
    return [(lo+.5+j,float(g[j])) for j in find_peaks(g,height=3)[0]]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('original','retained','candidate','csv','plate'):
        p.add_argument(n)
    a=p.parse_args()
    ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
    assert all(v.shape==(259,434,3) for v in ims)
    plate=Image.new('RGB',(792,490),'#f4ede3')
    d=ImageDraw.Draw(plate)
    with open(a.csv,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(('id','image','sigma','y','transition','x','strength'))
        for j,(im,tag) in enumerate(zip(ims,('ref','992','1043'))):
            ox=5+j*264
            for k,(l,t,r,b,oy) in {'C4':(1245,185,1282,221,17),'D2':(1260,229,1308,295,183)}.items():
                s=4
                d.text((ox,oy-15),f'{k} {tag}',fill='black')
                plate.paste(asim(im[t-175:b-175,l-876:r-876]).resize(((r-l)*s,(b-t)*s),Image.Resampling.NEAREST),(ox,oy))
                for sigma in (.65,1.15,1.65):
                    z=gaussian_filter(lum(im),sigma)
                    ys=range(200,218) if k=='C4' else range(231,293)
                    for y in ys:
                        if k=='C4':
                            # Read the bright return between dark turn and silhouette;
                            # the left bright cord peak and right edge are excluded.
                            expected=np.interp(y,[200,205,212,217],[1266,1263,1259,1259])
                            items=features(z,y,int(expected)-4,int(expected)+6,1)
                            items=[i for i in items if i[1]>=4]
                            choice=max(items,key=lambda q:q[1]-.7*abs(q[0]-expected),default=None)
                        else:
                            # Select the outer luma rise in a visually audited envelope.
                            # Wider at y249-255 where the reference is split.
                            expected=np.interp(y,[231,248,255,269,282,292],[1274,1280,1285,1291,1294,1294])
                            items=features(z,y,int(expected)-8,int(expected)+6,1)
                            items=[i for i in items if i[1]>=6]
                            choice=max(items,key=lambda q:q[0],default=None)
                        typ='return' if k=='C4' else 'outer'
                        w.writerow((k,tag,sigma,y,typ,*([choice[0],round(choice[1],3)] if choice else ['',''])))
                        if sigma==1.15 and choice:
                            x=ox+(choice[0]-l)*s; py=oy+(y-t)*s+2
                            d.ellipse((x-2,py-2,x+2,py+2),fill='#ffd330' if k=='C4' else '#18e3ed')
    d.text((5,465),'Gold: C4 inner light return. Cyan: D2 exterior candidate, not full strap width.',fill='black')
    plate.save(a.plate,quality=94)
if __name__=='__main__':
    main()
