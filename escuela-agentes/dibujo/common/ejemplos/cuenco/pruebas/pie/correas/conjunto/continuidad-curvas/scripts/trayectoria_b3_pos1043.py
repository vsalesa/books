"""Measure B3 inner fall relative to the visible lower edge, not its absolute y."""
import argparse,csv
from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.signal import find_peaks
from lote_planos_1015 import registered,lum,asim

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('original','retained','candidate','csv','plate'):
        p.add_argument(name)
    a=p.parse_args()
    ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
    assert all(v.shape==(259,434,3) for v in ims)
    l,t,r,b=1127,299,1154,339
    scale=7
    out=Image.new('RGB',(3*((r-l)*scale+12),(b-t)*scale+52),'#f4ede3')
    d=ImageDraw.Draw(out)
    with open(a.csv,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(('image','sigma','x','edge_y','edge_slope','fall_y','fall_strength','gap'))
        for j,(im,tag) in enumerate(zip(ims,('ref','992','1043'))):
            ox=6+j*((r-l)*scale+12)
            out.paste(asim(im[t-175:b-175,l-876:r-876]).resize(((r-l)*scale,(b-t)*scale),Image.Resampling.NEAREST),(ox,22))
            d.text((ox,5),tag,fill='black')
            for sigma in (.65,1.15,1.65):
                z=gaussian_filter(lum(im),sigma)
                g=np.diff(z,axis=0)
                for x in range(1130,1153):
                    col=g[:,x-876]
                    # Window follows the visible outer transition. Excludes texture
                    # on the strap above and the second skin line farther down.
                    nominal=318+(x-1130)*(.55 if tag=='ref' else .50)-(tag!='ref')
                    peaks=find_peaks(col,height=4)[0]
                    choices=[i for i in peaks if abs(i+175.5-nominal)<=3]
                    if not choices:
                        w.writerow((tag,sigma,x,'','','','',''))
                        continue
                    edge=max(choices,key=lambda i:col[i]-.7*abs(i+175.5-nominal))
                    falls=find_peaks(-col,height=4)[0]
                    inn=[i for i in falls if 4<=edge-i<=10]
                    inner=max(inn,key=lambda i:-col[i]) if inn else None
                    w.writerow((tag,sigma,x,edge+175.5,round(float(col[edge]),3),
                                '' if inner is None else inner+175.5,
                                '' if inner is None else round(float(-col[inner]),3),
                                '' if inner is None else edge-inner))
                    if sigma==1.15:
                        px=ox+(x-l)*scale+scale/2
                        for i,c in ((edge,'#23e1ee'),(inner,'#ffd43b')):
                            if i is not None:
                                py=22+(i+176-t)*scale
                                d.ellipse((px-2,py-2,px+2,py+2),fill=c)
    d.text((6,out.height-19),'Cyan: lower edge  /  Yellow: negative slope 4-10 px inside',fill='black')
    out.save(a.plate,quality=94)

if __name__=='__main__':
    main()
