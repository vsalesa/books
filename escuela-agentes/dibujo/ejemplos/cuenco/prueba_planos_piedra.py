"""Modela la cara iluminada de la piedra delantera, sin mover su apoyo.
Uso: python prueba_planos_piedra.py original.png
"""
import sys
import numpy as np
from scipy.ndimage import gaussian_filter,distance_transform_edt
from PIL import Image,ImageDraw,ImageFont
from zipfile import ZipFile
from io import BytesIO
from xml.etree import ElementTree as ET

W=np.array([.2126,.7152,.0722]); ROI=(876,448,1078,544)
def smooth(v):
    u=np.clip(v,0,1);return u*u*(3-2*u)
def paint(im,phase):
    arr=np.asarray(im).copy(); x0,y0,x1,y1=ROI
    Y,X=np.mgrid[y0:y1,x0:x1]
    roi=arr[y0:y1,x0:x1];rgb=roi[:,:,:3].astype(float)
    alpha=roi[:,:,3]/255
    gray=rgb@W
    mass=gaussian_filter(gray*alpha,7)/np.maximum(.001,gaussian_filter(alpha,7))
    residual=gray-mass
    gate=(smooth((X-x0)/12)*smooth((x1-X)/13)*smooth((Y-y0)/13)*smooth((y1-Y)/14)
          *smooth(distance_transform_edt(alpha>.95)/8))
    # Three surfaces: cool flank left; a slanting shoulder across the crown;
    # then the small lower plane. Width and strength of the shoulder vary.
    ridge=494-.145*(X-953)+.00105*(X-953)**2+2*np.sin((X-900)/26)
    face=smooth((X-(933+.63*(Y-493)))/48)
    belt=(15+18*face)*np.exp(-((Y-ridge)/(15+5*face))**2)
    foot=170-14*smooth((Y-(ridge+8))/32)
    field=foot+belt+6*face
    if phase=='B':
        # Tapered seams of value in a broad turning plane, not white strokes.
        flare=np.exp(-((X-977)/46)**2)
        arm1=np.exp(-((Y-(485-.20*(X-953)))/(6.2+3.4*face))**2)
        arm2=np.exp(-((Y-(500-.055*(X-951)))/(4.0+2.9*face))**2)
        arm3=np.exp(-((Y-(514-.25*(X-949)))/(5.5+2.2*face))**2)
        field+=flare*(4.4*arm1+7.0*arm2+3.6*arm3)
        field-=21*np.exp(-((X-912)/26)**2-((Y-501)/30)**2)
        field-=8*np.exp(-((X-944)/48)**2-((Y-468)/15)**2)
        field+=13*np.exp(-((X-1011)/40)**2-((Y-484)/24)**2)-11*smooth((Y-505)/19)
        # Reconnect the model with the lit upper rim, without painting beyond the alpha.
        field+=16*np.exp(-((Y-(469+.0014*(X-981)**2))/9)**2)*smooth((X-903)/48)
    # Retain sharp dark pores, but lower the bright repeated stipple Peak.
    grain=np.minimum(residual,0)*.90+np.maximum(residual,0)*(.62 if phase=="B" else .48)
    delta=.87*gate*(field+grain-gray)
    roi[:,:,:3]=np.rint(np.clip(rgb+delta[...,None],0,255)).astype('uint8')
    assert np.array_equal(arr[...,3],np.asarray(im)[...,3])
    return Image.fromarray(arr)

def main(path):
    ref=Image.open(path).convert('RGB')
    with ZipFile('CUENCO_MONTAJE_SEPIA.ora') as z:
        stack=list(ET.fromstring(z.read('stack.xml')).find('stack'))
        layers=[(el.get('name'),Image.open(BytesIO(z.read(el.get('src')))).convert('RGBA')) for el in reversed(stack)]
    stone=dict(layers)['Piedras']
    def build(layer):
        im=Image.new('RGBA',stone.size)
        for key,m in layers: im.alpha_composite(layer if key=='Piedras' else m)
        return im.convert('RGB')
    old=build(stone); A=build(paint(stone,'A'));B=build(paint(stone,'B'))
    for tag,q in [('A',A),('B',B)]:
        a=np.asarray(old);b=np.asarray(q);where=np.any(a!=b,axis=2);y,x=np.where(where)
        assert len(y)>0
        assert x.min()>=ROI[0] and x.max()<ROI[2] and y.min()>=ROI[1] and y.max()<ROI[3]
        print(tag,'pixeles',len(x), 'Y P05/P50/P95 del cambio',np.round(np.percentile((b[where].astype(float)-a[where])@W,[5,50,95]),1))
    panel=Image.new('RGB',(1696,510),'#e7ded2');d=ImageDraw.Draw(panel);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for n,(name,im) in enumerate(zip(['Original','Antes','A · Dos transiciones','B · Giro y luz ramificada'],[ref,old,A,B])):
        u=n*424+5;d.text((u,8),name,fill='#30251f',font=f)
        v=im.copy();v.thumbnail((410,209));panel.paste(v,(u,30))
        p=im.crop((1180,620,1482,818) if n==0 else (860,437,1081,582))
        p=p.resize((405,round(p.height*405/p.width)),Image.Resampling.LANCZOS)
        panel.paste(p,(u,237))
    panel.save('PIEDRA_DELANTERA_PLANOS_COMPARATIVA.jpg',quality=92,optimize=True)
if __name__=='__main__':main(sys.argv[1])
