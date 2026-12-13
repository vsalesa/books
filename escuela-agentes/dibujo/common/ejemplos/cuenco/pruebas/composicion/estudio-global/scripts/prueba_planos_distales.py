"""Modelado local F1/F2/F5, sin copiar píxeles de la referencia."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from zipfile import ZipFile
from io import BytesIO

# Roof envelopes and offset nail positions vary by the projected shape.
DIGITS=[
    # id, cx, cy, width, length, angle, nail offsets and half dimensions
    ('F1',1007,378,15,12,.54,-3,3,7.3,4.35),
    ('F2',976,372,12,10,.63,-2.5,3.8,6.6,3.95),
    ('F5',909,346,8.8,5.9,.85,-2,2,3.9,2.4),
]
def smoothstep(t):
    t=np.clip(t,0,1);return t*t*(3-2*t)
def scale(im,detail):
    arr=np.asarray(im).copy()
    y,x=np.mgrid[333:394,894:1032]
    region=arr[333:394,894:1032]
    base=region.astype(float)
    pts=[]
    for name,cx,cy,rx,ry,angle,nx,ny,nw,nh in DIGITS:
        c,s=np.cos(angle),np.sin(angle)
        u=(x-cx)*c+(y-cy)*s;v=-(x-cx)*s+(y-cy)*c
        roof=((u/rx)**2+(v/ry)**2)**.5
        a=.76*smoothstep((1.13-roof)/.4)
        luma=(205+10*np.exp(-((u+.3*rx)/(.84*rx))**2-((v+.3*ry)/(.83*ry))**2)
              -17*np.exp(-((v-.81*ry)/(.39*ry))**2)
              -9*np.exp(-((u-.84*rx)/(.38*rx))**2))
        if name=='F5':luma-=9
        if detail:
            # Rounded, partially lost nail seam and a short crease, not a closed white oval.
            un=(u-nx)/nw;vn=(v-ny)/nh
            rn=(np.abs(un)**2.4+np.abs(vn+.12*un)**2.3)**.5
            plate=smoothstep((1.07-rn)/.45)*(5+4*smoothstep(-vn))
            lip=np.exp(-((rn-.91)/.19)**2)*smoothstep((vn+.13)*1.8)*smoothstep((.98-un)*1.6)
            shallow=np.exp(-((v+ry*.44-.055*(u+1)**2)/.88)**2)*np.exp(-((u-1)/(.40*rx))**2)
            luma+=plate-8.5*lip-(2.5 if name=='F5' else 5.2)*shallow
        luma+=1.35*np.sin(.91*x+.81*y)*np.cos(1.7*y-.29*x)
        chroma=base-(base@np.array([.2126,.7152,.0722]))[...,None]
        region[:]=np.uint8(np.clip(np.round(region+a[...,None]*(luma[...,None]+chroma-region)),0,255))
        pts.append((name,int(np.count_nonzero(a>.01))))
    if detail:
        # Retraer el borde distal en dos perfiles, recuperando el plano receptor.
        # Solo parte superior de la suela: las costuras quedan fuera.
        for cx,cy,radius in [(1007,387.3,15),(976,380.4,12)]:
            dx=(x-cx)/radius
            edge=cy-2.7*dx**2-.045*(x-cx)
            band=smoothstep((1-np.abs(dx))/.36)*smoothstep((y-edge+.7)/2.6)*smoothstep((edge+7-y)/3)
            sample=arr[min(int(cy)+9,400),int(cx)-3:int(cx)+4].mean(axis=0)
            leather=sample[None,None,:]-6*np.exp(-((y-edge-1.6)/1.8)**2)[...,None]
            region[:]=np.uint8(np.clip(np.round(region+band[...,None]*(leather-region)),0,255))
    diff=np.any(np.asarray(im)!=arr,axis=2);yy,xx=np.where(diff)
    assert 894<=xx.min() and xx.max()<1032 and 333<=yy.min() and yy.max()<394
    print(detail,len(xx),(int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())),pts)
    return Image.fromarray(arr)

def main(path):
    ref=Image.open(path).convert('RGB')
    with ZipFile('CUENCO_MONTAJE_SEPIA.ora') as z:base=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
    a=scale(base,False);b=scale(base,True)
    p=Image.new('RGB',(1584,472),'#e7ded2');d=ImageDraw.Draw(p)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for j,(im,label) in enumerate(zip([ref,base,a,b],['Original','Antes','A · Planos distales','B · Retracción, uña y unión'])):
      x=j*396+6
      d.text((x,8),label,font=f,fill='#30251f')
      thumb=im.copy();thumb.thumbnail((380,175));p.paste(thumb,(x,32))
      for sy,box,w in [(222,(1193,415,1502,557) if not j else (872,311,1099,415),375),
                       (408,(1235,451,1439,529) if not j else (907,338,1057,398),150)]:
        crop=im.crop(box);crop=crop.resize((w,round(crop.height*w/crop.width)),Image.Resampling.LANCZOS)
        p.paste(crop,(x,sy))
    p.save('DEDOS_PLANOS_DISTALES_COMPARATIVA.jpg',quality=92,optimize=True)
if __name__=='__main__':main(sys.argv[1])
