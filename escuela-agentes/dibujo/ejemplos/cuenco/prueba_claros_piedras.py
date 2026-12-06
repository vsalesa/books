"""Modelar claros no periódicos sin mover las piedras. python prueba_claros_piedras.py original.png."""
import sys
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageDraw,ImageFont
from zipfile import ZipFile
from io import BytesIO
from xml.etree import ElementTree as ET

W=np.array([.2126,.7152,.0722])
def step(u):
    v=np.clip(u,0,1);return v*v*(3-2*v)
def patch(nodes,wh,soft):
    m=Image.new('L',wh);ImageDraw.Draw(m).polygon(nodes,fill=255)
    return gaussian_filter(np.asarray(m).astype(float)/255,soft)

def lights(rock,version):
    a=np.asarray(rock).copy();w,h=rock.size; yy,xx=np.mgrid[:h,:w]
    rgb=a[...,:3].astype(float);Y=rgb@W
    grain=Y-gaussian_filter(Y,2.4)
    rear=((xx>=103)&(xx<335)&(yy>=148)&(yy<237))
    front=((xx>=883)&(xx<1069)&(yy>=454)&(yy<518))
    support=step((a[...,3]/255.-.86)/.13)
    # Frozen outside the upper or middle illuminated faces, including all contact shadows.
    behind=step((xx-103)/14)*step((335-xx)/20)*step((yy-148)/12)*step((237-yy)/17)
    near=step((xx-883)/15)*step((1069-xx)/16)*step((yy-454)/12)*step((518-yy)/13)
    broad=gaussian_filter(Y,9)
    old_peak=step((broad-157)/56)*(np.maximum(grain-1.6,0)*.62+np.maximum(broad-197,0)*.30)
    # No mirrored or equidistant brush stamps: each plane gets its own outline.
    r0=patch([(127,218),(150,199),(183,178),(208,171),(234,175),(260,159),
              (286,156),(269,170),(240,191),(219,195),(192,211),(161,222)],(w,h),9)
    f0=patch([(921,485),(941,472),(963,477),(987,468),(1019,479),(1035,484),
              (1027,493),(1000,489),(976,494),(952,487)],(w,h),7)
    if version=='B':
        # One bright mass split on the left into three unequal, partially lost arms.
        fp=patch([(995,479),(976,481),(960,484),(941,492),(924,491),(942,501),
                  (951,498),(971,494),(961,504),(946,510),(956,516),(975,507),
                  (991,493),(1016,498),(1035,493),(1029,486),(1022,479)],(w,h),4.3)
        f0=.52*f0+.84*fp
        # Narrow turning plane on the rear stone, with an interrupted top edge.
        r1=patch([(146,213),(173,209),(189,198),(210,192),(229,181),(242,183),
                  (230,194),(205,206),(183,212),(166,218)],(w,h),4.5)
        r0=.60*r0+.68*r1
        # The repeatedly bright pitting is reduced preferentially near the former cap.
        cap_r=patch([(135,197),(188,158),(259,150),(283,163),(243,183),(188,203)],(w,h),9)
        cap_f=patch([(896,482),(929,455),(966,456),(1004,469),(991,482),(954,479),(925,489)],(w,h),8)
        old_peak=old_peak+(13*cap_f+10*cap_r)*step((broad-169)/49)
        f0*=.80
    # Carry existing pores into the new illumination, rather than making white lines.
    pores=np.clip(1+grain/24,.62,1.30)
    delta=support*((-old_peak+17*r0*pores)*behind+(-old_peak+19*f0*pores)*near)
    out=np.rint(np.clip(rgb+delta[...,None],0,255)).astype('uint8')
    a[...,:3]=out
    assert np.array_equal(a[...,3],np.asarray(rock)[...,3])
    return Image.fromarray(a),rear,front

def main(ref):
    with ZipFile('CUENCO_MONTAJE_SEPIA.ora') as z:
        stack=list(ET.fromstring(z.read('stack.xml')).find('stack'))
        layers=[(el.get('name'),Image.open(BytesIO(z.read(el.get('src')))).convert('RGBA')) for el in reversed(stack)]
    nm='Piedras';stone=dict(layers)[nm]
    def compose(plate):
        base=Image.new('RGBA',stone.size)
        for k,m in layers:base.alpha_composite(plate if k==nm else m)
        return base.convert('RGB')
    before=compose(stone); art=[Image.open(ref).convert('RGB'),before]
    for v in ('A','B'):
        rock,rear,front=lights(stone,v)
        now=compose(rock); aa,bb=np.asarray(before),np.asarray(now)
        change=np.any(aa!=bb,axis=2)
        assert not np.any(change & ~(rear|front))
        for name,zone in [('trasera',rear),('delantera',front)]:
            m=change&zone;assert m.sum()>0
            print(v,name,int(m.sum()),'delta Y P05/P50/P95',np.round(np.percentile((bb[m].astype(float)-aa[m])@W,[5,50,95]),2).tolist())
        art.append(now)
    bg=Image.new('RGB',(1696,631),'#e7ded2');d=ImageDraw.Draw(bg)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for n,(label,im) in enumerate(zip(['Original','Antes','A · Masas irregulares','B · Planos ramificados'],art)):
        x=n*424+5;d.text((x,8),label,font=f,fill='#30251f')
        th=im.copy();th.thumbnail((405,196));bg.paste(th,(x,30))
        boxes=[(129,201,446,398),(1185,632,1476,804)] if not n else [(100,142,335,289),(857,447,1082,580)]
        for row,box in zip([235,445],boxes):
            c=im.crop(box);c=c.resize((300,round(300*c.height/c.width)),Image.Resampling.LANCZOS)
            bg.paste(c,(x,row))
    bg.save('PIEDRAS_CLAROS_ORGANICOS_COMPARATIVA.jpg',quality=92,optimize=True)
if __name__=='__main__':main(sys.argv[1])
