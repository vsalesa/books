"""Reproduce the F1–F3 profile study; sample only the 690 pixels for each candidate."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates

def inputs(sources,original):
    p=Path(__file__).with_name('estudio_f1_f2_contactos.py')
    old=sys.argv
    try:
        sys.argv=[str(p),sources,original]
        scope={}; src=p.read_text()
        exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),scope)
    finally:
        sys.argv=old
    return tuple(scope[k] for k in ('base','ref','leather'))

# Phase assignments for the eight profile marks: F3 plantar arc, F2
# left valley, apex and right valley, F1 lower arc; do not infer occluded tips.
MARKS=[
    ('F3',(949,389),(951,389)),
    ('F3',(960,387),(962,390)),
    ('F2',(972,388),(972,389)),
    ('F2',(985,394),(986,393)),
    ('F2',(995,392),(994,390)),
    ('F2',(1005,388),(1003,387)),
    ('F1',(1025,389),(1021,393)),
    ('F1',(1041,386),(1038,390)),
]
PLAN={
    805:{'F1':(1,0)},             # Align the lower arc vertically only.
    806:{'F1':(.8,1)},            # Shift toward the adjoining toe, too.
    807:{'F2':(1,0)},             # Change the toe tip without moving the valleys laterally.
    808:{'F2':(1,1),'F3':(1,1)}, # Reconcile both sides of their shared step.
    809:{'F1':(.8,1),'F2':(1,1),'F3':(.8,.8)},
    810:{'F1':(1.35,1),'F2':(1.4,1),'F3':(1,1)}, # Stress test for crowded edges.
}
def study(base,protect,params):
    orig=np.asarray(base)
    Y,X=np.indices(orig.shape[:2],dtype=float);X+=876;Y+=175
    sw=np.zeros_like(X); dx=sw.copy();dy=sw.copy()
    for part,(xs,ys),(xt,yt) in MARKS:
        if part not in params: continue
        gy,gx=params[part]
        tx,ty=xs+(xt-xs)*gx,ys+(yt-ys)*gy
        r=((X-tx)/15.)**2+((Y-ty)/13.)**2
        w=np.maximum(0,1-r)**2*(~protect)
        sw+=w;dx+=w*(tx-xs);dy+=w*(ty-ys)
    factor=np.maximum(.65,sw)
    pos=(Y-175-dy/factor,X-876-dx/factor)
    out=np.stack([map_coordinates(orig[:,:,k],pos,order=1) for k in range(3)],axis=-1)
    ch=np.any(orig!=out,axis=-1)
    assert not np.any(ch&(protect|(sw==0)))
    return Image.fromarray(out),ch

BOX=(935,365,1056,403)
def crop(i):
    x,y,a,b=BOX
    return i.crop((x-876,y-175,a-876,b-175))
def points(im,k):
    o=crop(im).resize((484,152));d=ImageDraw.Draw(o)
    colors={'F1':'#00e9ff','F2':'#ffd512','F3':'#d7ff63'}
    for ix,(p,a,b) in enumerate(MARKS,1):
        c=a if k==0 else b
        x,y=(c[0]-BOX[0])*4,(c[1]-BOX[1])*4
        d.ellipse((x-3,y-3,x+3,y+3),outline=colors[p],width=2)
        d.text((x+3,y+3),str(ix),fill=colors[p])
    return o
def put(m,i,t,x,y,w,h):
    r=min(w/i.width,h/i.height)
    m.paste(i.resize((round(i.width*r),round(i.height*r)),Image.Resampling.BICUBIC),(x,y))
    ImageDraw.Draw(m).text((x+2,y-19),t,fill='#38291f',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14))

def main():
    base,ref,leather=inputs(*sys.argv[1:3])
    output={}
    for n,params in PLAN.items():
        i,m=study(base,leather>0,params);output[n]=(i,m)
        print(n,int(m.sum()))
    best=int(sys.argv[3]) if len(sys.argv)>3 else 809
    chosen,changes=output[best]
    red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(changes)*255))
    panel=Image.new('RGB',(1260,918),'#f4ede3')
    items=[('Original',ref),('690',base)]+[(str(k),v[0]) for k,v in output.items()]+[('50 %',Image.blend(ref,chosen,.5))]
    for n,(t,i) in enumerate(items):
        x,y=n%3*420,n//3*306
        put(panel,i,t,x,y+22,416,176)
        put(panel,crop(i),t,x,y+220,416,85)
    pre='PIE_F1_F3_PERFIL_DISTAL_'
    panel.save(pre+'COTEJO.jpg',quality=90,optimize=True)
    mask=Image.new('RGB',(1040,380),'#f4ede3')
    for j,(i,t) in enumerate(((points(ref,1),'Original'),(points(base,0),'690'),(crop(chosen),str(best)),(crop(red),'Rojo / Changes'))):
        put(mask,i,t,j%2*520,j//2*190+24,484,153)
    mask.save(pre+'ANCLAS.png',optimize=True)
if __name__=='__main__':main()
