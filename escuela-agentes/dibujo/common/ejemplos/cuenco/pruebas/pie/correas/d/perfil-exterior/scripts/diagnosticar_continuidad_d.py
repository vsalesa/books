"""Measure the heel silhouette at fixed heights. No painting or inferred joins."""
from pathlib import Path
import csv,sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates
H=Path(__file__).resolve().parent
sys.path.insert(0,str(H.parents[2]/'conjunto/anchos-registrados/scripts'))
from medir_bordes import sample,detect
CROP=(362,65,434,161)
HEIGHTS=tuple(range(244,332,2))
BOUNDS=(-22,22)
Q=[-2,-1,0,1,2]

def read_edge(img,y,is_ref):
    return detect(sample(img,(1287,y,1,0),Q,is_ref or None),BOUNDS,1)

def registered(a,size):
    yy,xx=np.indices((size[1],size[0]),dtype=float)
    coord=(237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy)
    return Image.fromarray(np.uint8(np.clip(np.stack([map_coordinates(a[...,k],coord,order=1) for k in range(3)],-1)+.5,0,255)))

def main():
    rp,bp,cp,dest=map(Path,sys.argv[1:])
    dest.mkdir(parents=True,exist_ok=True)
    imgs=[Image.open(p).convert('RGB') for p in (rp,bp,cp)]
    values=[np.asarray(z,float) for z in imgs]
    cols=['original','982','985']
    readings={}
    for y in HEIGHTS:
        readings[y]=[read_edge(z,y,i==0) for i,z in enumerate(values)]
    with (dest/'continuidad_d.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['y','image','outer_x','local_floor_px','dx_per_dy_4px','detection'])
        for y in HEIGHTS:
            for i,e in enumerate(readings[y]):
                a=readings[y-2][i][0] if y-2 in readings else None
                b=readings[y+2][i][0] if y+2 in readings else None
                slope=round((b[0]-a[0])/4,3) if a and b and e[0] else ''
                writer.writerow([y,cols[i],round(1287+e[0][0],2) if e[0] else '',round(e[0][1],2) if e[0] else '',slope,e[1]])
    x0,y0,x1,y1=CROP
    w,h=(x1-x0)*4,(y1-y0)*4
    sheet=Image.new('RGB',(3*w,2*(h+20)),'#f8f2eb')
    clean=[registered(values[0],imgs[1].size),*imgs[1:]]
    for i,img in enumerate(clean):
        cut=img.crop(CROP).resize((w,h),Image.Resampling.LANCZOS)
        sheet.paste(cut,(w*i,20))
        d=ImageDraw.Draw(cut)
        for y,vals in readings.items():
            row=vals[i][0]
            if row:
                x,yplot=(1287+row[0]-876-x0)*4,(y-175-y0)*4
                d.ellipse((x-2,yplot-2,x+2,yplot+2),fill='#36dbfe',outline='#222')
        sheet.paste(cut,(i*w,h+40))
        dt=ImageDraw.Draw(sheet)
        dt.text((i*w+6,3),['Original','982','985'][i],fill='#38291f')
        dt.text((i*w+6,h+23),'Detected transitions',fill='#38291f')
    sheet.save(dest/'CONTINUIDAD_PERFIL_D.jpg',quality=95)
if __name__=='__main__':main()
