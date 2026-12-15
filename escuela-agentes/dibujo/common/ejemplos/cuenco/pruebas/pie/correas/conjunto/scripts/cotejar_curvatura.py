"""Show the reference physically above a clean study with 50% opacity."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates
AREAS={'A':(69,82,251,227),'B':(220,92,357,181),'C':(260,0,410,83),'D':(357,44,434,161)}
def main():
    ref,pic,dest=sys.argv[1:]
    a=np.asarray(Image.open(ref).convert('RGB'),float)
    b=Image.open(pic).convert('RGB')
    w,h=b.size; y,x=np.indices((h,w),dtype=float)
    xy=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.uint8(np.clip(np.stack([map_coordinates(a[...,k],xy,order=1) for k in range(3)],-1)+.5,0,255)))
    pages=(o,b,Image.blend(b,o,.5))
    g=12; tile=438; font=ImageFont.truetype('DejaVuSans-Bold.ttf',23)
    heights=[h+40]+[round((y1-y0)*tile/(x1-x0))+40 for x0,y0,x1,y1 in AREAS.values()]
    sheet=Image.new('RGB',(3*tile+2*g,sum(heights)),'#f8f2eb')
    d=ImageDraw.Draw(sheet); top=0
    for (label,box),height in zip([('',(0,0,w,h)),*AREAS.items()],heights):
        for i,(tag,img) in enumerate(zip(('Original','986','Original + 986 · 50 %'),pages)):
            x=i*(tile+g)
            d.text((x+8,top+7),f'{label}  {tag}'.strip(),font=font,fill='#38291f')
            sheet.paste(img.crop(box).resize((tile,height-40),Image.Resampling.LANCZOS),(x,top+36))
        top+=height
    sheet.save(dest,quality=90,optimize=True)
if __name__=='__main__':main()
