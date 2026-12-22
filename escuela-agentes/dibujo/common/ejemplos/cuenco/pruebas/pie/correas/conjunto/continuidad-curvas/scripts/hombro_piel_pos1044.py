"""Audit the D5 skin shoulder separately from its protected contact shadow."""
import argparse,csv
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from scipy.signal import find_peaks
from lote_planos_1015 import registered,lum,asim

IMAGES=('ref','992','1043','1044')
WINDOWS=(('pre_drop',-1,1252,1256),('return',1,1255,1262),
         ('skin_drop',-1,1258,1263.5),('shadow',-1,1263.5,1271.5))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('original','base','prior','candidate','csv','plate'):
        p.add_argument(n)
    a=p.parse_args()
    ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.base,a.prior,a.candidate)]
    assert all(v.shape==(259,434,3) for v in ims)
    hold=np.s_[255-175:287-175,1264-876:1273-876]
    assert all(np.array_equal(ims[1][hold],im[hold]) for im in ims[2:])
    l,t,r,b,scale=1248,261,1275,280,7
    span=(r-l)*scale+12
    plate=Image.new('RGB',(4*span,(b-t)*scale+45),'#f4ede3')
    draw=ImageDraw.Draw(plate)
    with open(a.csv,'w',newline='') as f:
        out=csv.writer(f,lineterminator='\n');out.writerow(('image','sigma','y','transition','x','strength'))
        for j,(im,tag) in enumerate(zip(ims,IMAGES)):
            ox=6+j*span
            draw.text((ox,5),tag,fill='black')
            plate.paste(asim(im[t-175:b-175,l-876:r-876]).resize(((r-l)*scale,(b-t)*scale),Image.Resampling.NEAREST),(ox,22))
            for s in (.65,1.15,1.65):
                z=gaussian_filter(lum(im),s)
                for y in range(263,277):
                    g=np.diff(z[y-175,l-876:r+1-876])
                    for name,sign,lo,hi in WINDOWS:
                        m=sign*g
                        ix=[i for i in find_peaks(m,height=2)[0] if lo<=l+i+.5<=hi]
                        i=max(ix,key=lambda i:m[i],default=None)
                        out.writerow((tag,s,y,name,*([l+i+.5,round(float(m[i]),4)] if i is not None else ['',''])))
                        if s==1.15 and i is not None:
                            x=ox+(i+.5)*scale;py=22+(y-t)*scale+scale/2
                            color={'pre_drop':'#e63345','return':'#ffd327','skin_drop':'#fa8834','shadow':'#20e5ec'}[name]
                            draw.ellipse((x-2,py-2,x+2,py+2),fill=color)
    draw.text((6,plate.height-18),'Red: entry drop. Gold: return. Orange: skin fall. Cyan: shadow.',fill='black')
    plate.save(a.plate,quality=94)
if __name__=='__main__':main()
