"""Plan callouts, not control points to be used in painting."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates
AREAS={'A':(69,82,251,227),'B':(220,92,357,181),'C':(260,0,410,83),'D':(355,47,434,162)}
# ((relative label center), (relative target in the crop))
MARKS={
 'A':[((.09,.12),(.23,.36)),((.51,.10),(.63,.23)),((.40,.56),(.64,.62)),((.94,.52),(.91,.73)),((.47,.93),(.65,.94))],
 'B':[((.09,.63),(.11,.47)),((.35,.10),(.41,.21)),((.42,.88),(.53,.71)),((.92,.72),(.79,.90))],
 'C':[((.11,.43),(.16,.18)),((.48,.85),(.44,.62)),((.69,.29),(.69,.66)),((.94,.12),(.88,.27))],
 'D':[((.91,.16),(.61,.20)),((.91,.56),(.79,.66)),((.39,.68),(.58,.65)),((.32,.90),(.35,.94)),((.15,.42),(.47,.44))]
 }
COLORS={'A':'#53def4','B':'#ffd659','C':'#a9ee96','D':'#eec6ff'}
def main():
    rp,bp,dest=sys.argv[1:]
    raw=np.asarray(Image.open(rp).convert('RGB'),float)
    b=Image.open(bp).convert('RGB')
    y,x=np.indices((b.height,b.width),dtype=float)
    xy=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.uint8(np.clip(np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],-1)+.5,0,255)))
    w=462;gap=10; labelh=35
    hs=[min(530,round(w*(y1-y0)/(x1-x0)))+labelh for x0,y0,x1,y1 in AREAS.values()]
    sheet=Image.new('RGB',(2*w+gap,sum(hs)),'#f8f2eb')
    title=ImageFont.truetype('DejaVuSans-Bold.ttf',23)
    id_font=ImageFont.truetype('DejaVuSans-Bold.ttf',22)
    y0=0
    for (k,box),rowh in zip(AREAS.items(),hs):
        h=rowh-labelh
        for i,(tag,img) in enumerate(zip(('Original','986'),(o,b))):
            x0=i*(w+gap); top=y0+labelh
            tile=img.crop(box)
            # Same isotropic scale and padding for each pair.
            scale=min(w/tile.width,h/tile.height);tw,th=round(tile.width*scale),round(tile.height*scale)
            x1,y1=x0+(w-tw)//2,top+(h-th)//2
            sheet.paste(tile.resize((tw,th),Image.Resampling.LANCZOS),(x1,y1))
            d=ImageDraw.Draw(sheet);d.text((x0+9,y0+3),f'{k}  {tag}',font=title,fill='#38291f')
            if i:
                for n,((lx,ly),(tx,ty)) in enumerate(MARKS[k],1):
                    color='#ff80c8' if (k,n)==('D',5) else COLORS[k]
                    p=(x1+lx*tw,y1+ly*th);q=(x1+tx*tw,y1+ty*th)
                    d.line((*p,*q),width=7,fill='#171717');d.line((*p,*q),width=3,fill=color)
                    if (k,n)==('D',5):
                        d.ellipse((x1+.31*tw,y1+.24*th,x1+.55*tw,y1+.55*th),outline='#212121',width=7)
                        d.ellipse((x1+.31*tw,y1+.24*th,x1+.55*tw,y1+.55*th),outline=color,width=3)
                    else:
                        d.ellipse((q[0]-5,q[1]-5,q[0]+5,q[1]+5),fill=color,outline='#171717',width=2)
                    d.rounded_rectangle((p[0]-22,p[1]-15,p[0]+22,p[1]+15),radius=6,fill='#272727',outline=color,width=3)
                    d.text(p,f'{k}{n}',anchor='mm',font=id_font,fill=color)
        y0+=rowh
    assert sum(map(len,MARKS.values()))==18
    sheet.save(dest,quality=90,optimize=True)
if __name__=='__main__':main()
