"""Visual annotation layer for unilateral detections; the clean study is unchanged."""
import csv,sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates

ref,baseline,table,out=sys.argv[1:]
base=Image.open(baseline).convert('RGB')
raw=np.asarray(Image.open(ref).convert('RGB'),float)
y,x=np.indices((base.height,base.width),dtype=float)
m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
registered=Image.fromarray(np.uint8(np.clip(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1)+.5,0,255)))
rows=list(csv.DictReader(open(table)))
s=3; w=122; h=100
sheet=Image.new('RGB',(3*s*w,2*(s*h+20)),'#f8f2eb')
for i,(k,(left,top)) in enumerate({'A':(143,123),'B':(217,85),'D':(312,63)}.items()):
    for j,(name,img,field) in enumerate([('Original',registered,'ref_px'),('982',base,'base_px')]):
        a,b=i*s*w,j*(s*h+20)
        view=img.crop((left,top,left+w,top+h)).resize((w*s,h*s),Image.Resampling.LANCZOS)
        pen=ImageDraw.Draw(view)
        for e in rows:
            if e['strap']!=k or e['stable_three']!='1':continue
            t=float(e[field]);x0,y0=float(e['x'])-876,float(e['y'])-175
            nx,ny=float(e['nx']),float(e['ny']);z=np.hypot(nx,ny)
            x1,y1=(x0+t*nx/z-left)*s,(y0+t*ny/z-top)*s
            pen.ellipse((x1-2,y1-2,x1+2,y1+2),fill='#36dbfe' if e['side']=='left' else '#ffee58',outline='#222')
        sheet.paste(view,(a,b+20)); ImageDraw.Draw(sheet).text((a+6,b+4),f'{k} - {name}',fill='#38291f')
sheet.save(out,quality=95)
