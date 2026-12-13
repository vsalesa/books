"""M2a: separar el modelado del pliegue de la trama. python prueba_masas_m2a.py original.png."""
import sys
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter

def main(ref):
    with ZipFile('CUENCO_MONTAJE_SEPIA.ora') as z:
        stack=list(ET.fromstring(z.read('stack.xml')).find('stack'))
        layers=[(el.get('name'),Image.open(BytesIO(z.read(el.get('src')))).convert('RGBA')) for el in reversed(stack)]
    name='Manta'; raw=np.asarray(dict(layers)[name])
    def render(cloth):
        out=Image.new('RGBA',cloth.size)
        for k,im in layers:out.alpha_composite(cloth if k==name else im)
        return out.convert('RGB')
    w,h=layers[0][1].size
    y,x=np.mgrid[:h,:w]
    def fall(d):return np.exp(-d*d)
    def smooth(a):
        u=np.clip(a,0,1);return u*u*(3-2*u)
    # First fix planes: a curved ridge and a broad shadow with a short contact core.
    # This layer does not create grain, outlines, new silhouette, or a global curve.
    u=(x-625)/220.
    ridge=525+.00024*(x-620)**2+.8*np.sin(x*.027)
    mask=smooth((x-385)/100)*smooth((870-x)/70)*smooth((y-478)/24)*smooth((569-y)/27)*smooth((raw[...,3]/255-.78)/.18)
    dark=-(14+5*fall((x-725)/98))*fall((y-(ridge+12))/(11-3*u))
    direct=(4+2*fall((x-520)/75))*fall((y-(ridge-4))/9.)
    added=(dark+direct)*mask
    b=raw.copy()
    b[...,:3]=np.clip(np.round(b[...,:3]+added[...,None]),0,255).astype('uint8')
    assert np.array_equal(raw[...,3],b[...,3])
    before,after=render(Image.fromarray(raw)),render(Image.fromarray(b))
    aa,bb=np.asarray(before),np.asarray(after)
    diff=np.any(aa!=bb,axis=2); yy,xx=np.where(diff)
    assert 385<xx.min() and xx.max()<870 and 478<yy.min() and yy.max()<569
    print('pixels',len(xx),'rect',int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max()))
    luma=lambda arr:arr.astype(float) @ [.2126,.7152,.0722]
    for label,img in [('A',aa),('B',bb)]:
        l=luma(img)[500:549,550:784]
        print(label,'Y (P10/P50/P90)',np.round(np.percentile(l,[10,50,90]),2).tolist())
    art=[Image.open(ref).convert('RGB'),before,after]
    bg=Image.new('RGB',(1416,495),'#e7ded2'); d=ImageDraw.Draw(bg)
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for i,im in enumerate(art):
        x0=i*472+7
        d.text((x0,7),['Original','A · Antes','B · Masas separadas'][i],fill='#30251f',font=f)
        prev=im.copy();prev.thumbnail((455,219));bg.paste(prev,(x0,32))
        rect=(465,594,1215,787) if not i else (338,458,897,603)
        cut=im.crop(rect);cut=cut.resize((455,117),Image.Resampling.LANCZOS)
        bg.paste(cut,(x0,260))
        d.text((x0,388),'Prueba reducida: lectura sin microdetalle',fill='#30251f',font=f)
        bg.paste(cut.resize((205,53)).filter(ImageFilter.GaussianBlur(2.2)),(x0,418))
    bg.save('MANTA_M2A_MASAS_COMPARATIVA.jpg',quality=90,optimize=True)
if __name__=='__main__':main(sys.argv[1])
