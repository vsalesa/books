"""Labeled orientation map, not a paint layer or a set of measured edges."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates

def main():
    ref,pic,dest=sys.argv[1:]
    a=np.asarray(Image.open(ref).convert('RGB'),float)
    b=Image.open(pic).convert('RGB')
    w,h=b.size
    y,x=np.indices((h,w),dtype=float)
    xy=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.uint8(np.clip(np.stack([map_coordinates(a[...,k],xy,order=1) for k in range(3)],-1)+.5,0,255)))
    # Letter location and endpoint use the same registered crop for both views.
    points={'A':((163,150),(207,170)),'B':((299,104),(280,135)),
            'C':((343,12),(306,36)),'D':((378,111),(414,116))}
    color={'A':'#53def4','B':'#ffd659','C':'#a9ee96','D':'#eec6ff'}
    s=2; gap=12; header=47
    sheet=Image.new('RGB',(s*w*2+gap,s*h+header),'#f8f2eb')
    font=ImageFont.truetype('DejaVuSans-Bold.ttf',28)
    for i,img in enumerate((o,b)):
        x0=i*(s*w+gap)
        sheet.paste(img.resize((w*s,h*s),Image.Resampling.LANCZOS),(x0,header))
        d=ImageDraw.Draw(sheet)
        d.text((x0+15,7),('Original','986')[i],font=font,fill='#38291f')
        for mark,(src,tgt) in points.items():
            sx,sy=x0+s*src[0],header+s*src[1]
            tx,ty=x0+s*tgt[0],header+s*tgt[1]
            d.line((sx,sy,tx,ty),fill='#212121',width=9)
            d.line((sx,sy,tx,ty),fill=color[mark],width=5)
            d.ellipse((tx-7,ty-7,tx+7,ty+7),fill=color[mark],outline='#212121',width=2)
            d.ellipse((sx-18,sy-18,sx+18,sy+18),fill='#272727',outline=color[mark],width=4)
            d.text((sx,sy),mark,font=font,fill=color[mark],anchor='mm')
    sheet.save(dest,quality=91,optimize=True)
if __name__=='__main__': main()
