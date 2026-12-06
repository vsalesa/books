"""Compara el contraste global sin modificar el montaje: python prueba_contraste_global.py original.png."""
import sys
from io import BytesIO
from zipfile import ZipFile
from PIL import Image,ImageDraw,ImageFont
import json
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator

W=np.array([.2126,.7152,.0722])

def curve(im, knots):
    rgb=np.asarray(im).astype(np.float32)
    y=rgb@W
    mass=gaussian_filter(y,9,mode='reflect')
    to=PchipInterpolator([0,72,125,170,210,239,255],knots)
    delta=to(mass)-mass
    # Leave fine graphite and contact transitions on top of the global curve.
    out=np.rint(np.clip(rgb+delta[...,None],0,255)).astype(np.uint8)
    active=(out.min(axis=2)>0)&(out.max(axis=2)<255)
    assert np.max(np.abs((out[...,0].astype(int)-out[...,2])[active]-(rgb[...,0]-rgb[...,2])[active]))<=1
    return Image.fromarray(out)

def metrics(im,pairs):
    y=np.asarray(im).astype(float)@W
    result={}
    for name,b in pairs.items():
        x1,y1,x2,y2=b; patch=y[y1:y2,x1:x2]
        p=np.percentile(patch,[5,50,95]); result[name]=np.round([*p,p[2]-p[0]],2).tolist()
    return result

def render(ref):
    original=Image.open(ref).convert('RGB')
    with ZipFile('CUENCO_MONTAJE_SEPIA.ora') as z:
        before=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
    a=curve(before,[0,76,124,165,202,229,244])
    b=curve(before,[0,73,125,166,193,221,240])
    source_boxes=[(650,512,1230,806),(1190,315,1810,680)]
    study_boxes=[(473,384,897,599),(864,235,1317,501)]
    stat={}
    plate=Image.new('RGB',(1760,620),'#e7ded2'); d=ImageDraw.Draw(plate)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for n,(label,im) in enumerate(zip(['Original','Antes','A · Compresión suave','B · Medios y luces contenidos'],[original,before,a,b])):
        x=n*440+5
        arr=np.asarray(im)
        d.text((x,8),label,font=font,fill='#30251f')
        thumb=im.copy();thumb.thumbnail((430,206));plate.paste(thumb,(x,29))
        crops=source_boxes if n==0 else study_boxes
        dims=im.size
        stat[label]=metrics(im,{'escena':(0,0,*dims),'madera_manta':crops[0],'piel_y_suela':crops[1]})
        for row,box,ww in zip([267,443],crops,[318,270]):
            cut=im.crop(box);cut=cut.resize((ww,round(ww*cut.height/cut.width)),Image.Resampling.LANCZOS);plate.paste(cut,(x,row))
        d.text((x,239),'Rango P5–P95: '+str(stat[label]['escena'][-1]),font=font,fill='#30251f')
    print(json.dumps(stat,ensure_ascii=False,indent=2))
    plate.save('CONTRASTE_GLOBAL_CUENCO_COMPARATIVA.jpg',quality=90,optimize=True)
if __name__=='__main__':render(sys.argv[1])
