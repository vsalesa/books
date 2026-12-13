"""Render controles de trenzado. Ejecución: python prueba_trenzado_r2a.py original.png."""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from PIL import Image, ImageDraw, ImageFont
from estudio_nudo_y_dedos import knot, ramp, ZipFile, ET, BytesIO

def braided(im,fine=False):
    a=np.asarray(im).copy()
    y,x=np.mgrid[205:279,569:728]
    pts=np.array([(555,218),(562,237),(577,253),(599,263),(628,268),(659,269),(687,266),(706,257),(718,245),(721,227)])
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
    t=np.linspace(0,s[-1],700); line=CubicSpline(s,pts,axis=0)(t)
    dist,k=cKDTree(line).query(np.c_[x.ravel(),y.ravel()])
    k=k.reshape(x.shape); dist=dist.reshape(x.shape)
    tan=np.gradient(line,axis=0);tan/=np.linalg.norm(tan,axis=1)[:,None]
    along=t[k];cross=(y-line[k,1])*tan[k,0]-(x-line[k,0])*tan[k,1]
    pitch=9.5 if fine else 11.6
    half=2.15 if fine else 2.45
    pos=along/pitch+.045*np.sin(along*.16)
    u=pos+cross*.078;v=pos-cross*.094+.43
    frac=lambda a:a-np.rint(a)
    shade=lambda d: ramp(1-np.abs(d)/.35)
    ru=shade(frac(u));rv=shade(frac(v))
    over=(np.rint(u)+np.rint(v))%2==0
    # Where both families intersect, the lower one is partly obscured.
    vis_u=ru*(1-rv*.91*(~over))
    vis_v=rv*(1-ru*.91*over)
    fiber=2.4*np.sin(cross*5+along*1.1)+1.2*np.sin(cross*7-along*2.7)
    body=163+31*np.sqrt(np.maximum(0,1-(cross/5.5)**2))
    tnew=body-half*3+17*vis_u+14*vis_v-6*np.minimum(ru,rv)+fiber
    if fine:
        # Short contact cuts, not an overall dark filter.
        tnew-=21*np.maximum(ru*rv, .55*shade(frac(u-.27))*rv)
    r=a[205:279,569:728]
    mask=ramp((x-574)/11)*ramp((5.9-dist)/1.1)*(r[...,3]>0)
    rgb=np.round(r[...,:3]+mask[...,None]*(tnew[...,None]+[5,-1,-8]-r[...,:3]))
    r[...,:3]=np.clip(rgb,0,255).astype('uint8')
    assert np.array_equal(a[...,3],np.asarray(im)[...,3])
    return Image.fromarray(a)

def render(ref):
    with ZipFile('CUENCO_MONTAJE_SEPIA.ora') as z:
        stack=list(ET.fromstring(z.read('stack.xml')).find('stack'))
        layers=[(el.get('name'),Image.open(BytesIO(z.read(el.get('src')))).convert('RGBA')) for el in reversed(stack)]
    edits=knot(layers); key='Tramo visible del cordel'
    def compose(extra):
        out=Image.new('RGBA',layers[0][1].size)
        for k,m in layers:out.alpha_composite(extra.get(k,m))
        return out.convert('RGB')
    before=compose(edits)
    variants=[compose({**edits,key:braided(edits[key],fine)}) for fine in (False,True)]
    art=[Image.open(ref).convert('RGB'),before,*variants]
    board=Image.new('RGB',(1400,378),'#e7ded2'); d=ImageDraw.Draw(board)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
    for i,im in enumerate(art):
        x=i*350+5
        d.text((x,8),['Original','Antes','A · Cruce ancho','B · Cruce fino'][i],fill='#30251f',font=font)
        im2=im.copy(); im2.thumbnail((340,166));board.paste(im2,(x,32))
        rect=(722,263,1005,375) if i==0 else (549,197,745,279)
        crop=im.crop(rect);crop.thumbnail((340,150))
        crop=crop.resize((340,round(340*crop.height/crop.width)),Image.Resampling.LANCZOS)
        board.paste(crop,(x,218))
    for label,im in zip(('A','B'),variants):
        diff=np.any(np.asarray(before)!=np.asarray(im),axis=2)
        y,x=np.where(diff)
        assert len(x)>0 and min(x)>=575 and max(x)<728 and min(y)>=205 and max(y)<279
        print(label,len(x),[int(min(x)),int(min(y)),int(max(x)),int(max(y))],round(float(np.asarray(before)[diff].mean()),2),round(float(np.asarray(im)[diff].mean()),2))
    board.save('CUERDA_R2A_TRENZADO_COMPARATIVA.jpg',quality=90,optimize=True)
if __name__=='__main__': render(sys.argv[1])
