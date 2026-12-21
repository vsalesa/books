"""Measure longitudinal continuity without rendering a new study."""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import registered,lum

# Global raster coords of the 434x259 aligned crop; principal axis of each trace.
BOXES={'A4b':(1109,342,1124,355,'y'), 'C1':(1186,218,1201,231,'x'),
       'D1':(1261,244,1281,261,'y')}
def crop(im,box):
    x,y,r,b,_=box
    return im[y-175:b-175,x-876:r-876]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for a in ('original','retained','prior','latest','destination'): p.add_argument(a,type=Path)
    a=p.parse_args()
    ims=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.prior,a.latest)]
    assert all(v.shape==(259,434,3) for v in ims)
    a.destination.mkdir(parents=True,exist_ok=True)
    names=['original','992','1041','1042']
    canvas=Image.new('RGB',(716,463),'#eee6da')
    d=ImageDraw.Draw(canvas)
    with (a.destination/'continuidad_caras_pos1042.csv').open('w',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(('id','image','axis','x','y','relative_Y','relative_R_minus_G','relative_G_minus_B','fine_Y','longitudinal_curvature_Y'))
        for i,(k,box) in enumerate(BOXES.items()):
            x0,y0,x1,y1,axis=box
            d.text((5,i*154+4),k,fill='black')
            for j,(name,im) in enumerate(zip(names,ims)):
                iv=crop(im,box)
                x=4+j*178;y=i*154+22
                pm=Image.fromarray(np.uint8(np.clip(np.rint(iv),0,255))).resize(((x1-x0)*7,(y1-y0)*7),Image.Resampling.NEAREST)
                canvas.paste(pm,(x,y+13));d.text((x,y),name,fill='black')
                yy=lum(im)
                local=im-gaussian_filter(im,(2.25,2.25,0))
                ry=lum(local)
                fine=yy-gaussian_filter(yy,.85)
                soft=gaussian_filter(yy,.7)
                dim=int(axis=='x')
                curve=np.roll(soft,1,dim)+np.roll(soft,-1,dim)-2*soft
                for y in range(y0,y1):
                    for x in range(x0,x1):
                        ix=(y-175,x-876)
                        r,g,b=local[ix]
                        w.writerow((k,name,axis,x,y,*[f'{v:.3f}' for v in (ry[ix],r-g,g-b,fine[ix],curve[ix])]))
    canvas.save(a.destination/'CONTINUIDAD_CARAS_POS1042.jpg',quality=94)
if __name__=='__main__': main()
