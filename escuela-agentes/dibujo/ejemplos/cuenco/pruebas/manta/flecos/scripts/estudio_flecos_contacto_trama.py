#!/usr/bin/env python3
"""A/B of deeper fringe contact and one structured woven border; no source pixels."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter,gaussian_filter1d,shift
from estudio_flecos_detalle import study, smooth
from estudio_cuenco_sombra_apoyo import layers

def tonal(cloth):
    a=np.asarray(cloth).copy()
    h,w=a.shape[:2];y,x=np.ogrid[:h,:w]
    edge=gaussian_filter1d(np.max(np.where(a[:,:,3]>165,np.arange(h)[:,None],0),axis=0).astype(float),3)
    v=edge[None,:]-y
    g=smooth((x-106)/26)*smooth((426-x)/27)*smooth((v-2)/4)*smooth((63-v)/18)
    g*=smooth((a[:,:,3].astype(float)-172)/78)
    # Warp the interlocking pairs rather than repeat a hatch onto the surface.
    u=x+.048*v+.0032*v**2+1.6*np.sin(x/29+v/13)
    q=v*(.99+.13*np.sin(x/45))+2.7*np.sin(x/16)+1.4*np.sin(v/8+x/21)
    ur=u/7.7; qr=q/6.1
    cx=np.floor(ur+.5);cy=np.floor(qr+.5)
    uu=ur-cx;vv=qr-cy
    along=(cx.astype(int)+cy.astype(int))%2==0
    long=np.where(along,uu,vv);short=np.where(along,vv,uu)
    area=.69+.23*np.sin(cx*1.831+cy*.776)+.08*np.cos(cx*.718-cy*2.613)
    bend=.066*np.cos(5*long+cx*.83+cy*.64)
    light=32*np.exp(-((short+bend-.09)/.16)**2-(long/.38)**2)
    dark=41*np.exp(-((short+bend+.19)/.19)**2-(long/.48)**2)
    opening=6*np.exp(-((np.abs(long)-.46)/.13)**2)
    rng=np.random.default_rng(20261206)
    grain=rng.normal(0,1.8,a.shape[:2])
    raw=(area*(light-dark)-opening+grain)*g
    fx=(raw-gaussian_filter(raw,5))*np.minimum(1,2*g)
    a[:,:,:3]=np.clip(np.round(a[:,:,:3].astype(float)+fx[:,:,None]),0,255).astype('uint8')
    return Image.fromarray(a)

def contact(threads, shadow, cloth):
    a=np.asarray(shadow).copy()
    t=np.asarray(threads)[:,:,3].astype(float)/255
    existing=a[:,:,3].astype(float)/255
    footprint=gaussian_filter(shift(t,(3.4,2.4),order=1,mode="constant"),1.65)
    inner=gaussian_filter(shift(t,(1.6,.7),order=1,mode="constant"),.92)
    h,w=t.shape
    yy,xx=np.ogrid[:h,:w]
    aa=np.asarray(cloth)[:,:,3]
    edge=gaussian_filter1d(np.max(np.where(aa>165,np.arange(h)[:,None],0),axis=0).astype(float),3)
    span=yy-edge
    taper=.25+.75*np.exp(-((span-9)/12)**2)
    density=np.clip((footprint-.06)*.51+(inner-.18)*.27,0,.33)*taper
    delta=existing*.12+density
    a[:,:,:3]=[53,47,43]
    a[:,:,3]=np.uint8(np.round(np.clip(existing+delta,0,.62)*255))
    return Image.fromarray(a)

def study_patch(path):
    _,prior,cloth,threads,shadow=study(path)
    ls=layers(path)
    dark=contact(threads,shadow,cloth); woven=tonal(cloth)
    def compose(tile,s):
        o=Image.new("RGBA",cloth.size)
        for key,im in ls:
            if key=="Manta":o.alpha_composite(s);o.alpha_composite(tile);o.alpha_composite(threads)
            else:o.alpha_composite(im)
        return o
    assert np.array_equal(np.asarray(prior),np.asarray(compose(cloth,shadow)))
    assert np.array_equal(np.asarray(woven)[:,:,3],np.asarray(cloth)[:,:,3])
    a,b=compose(cloth,dark),compose(woven,dark)
    for label,before,after in [("contacto",prior,a),("trama",a,b)]:
        m=np.asarray(before);n=np.asarray(after)
        ys,xs=np.where(np.any(m!=n,axis=2))
        assert len(xs)>1200 and xs.min()>75 and xs.max()<435 and ys.min()>375 and ys.max()<585
        print(label,len(xs),(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max())),
            float(np.percentile(np.abs(m[:,:,:3].astype(float)-n[:,:,:3]).mean(2)[ys,xs],95)))
    return prior,a,b

def compare(ref,imgs):
    o=Image.new("RGB",(1510,606),"#f3efe6")
    d=ImageDraw.Draw(o);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Borde de la manta · contacto más oscuro y cruces de la trama",font=font(29),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,*imgs),("Original · referencia","Antes · hebras largas","A · solo sombra de contacto","B · sombra y trama del borde"))):
        sx=20+j*372;d.text((sx,63),label,font=font(17),fill="#3e342a")
        for sy,region in [(94,(0,0,*im.size)),(318,(142,564,617,788) if not j else (95,392,433,557))]:
            c=im.crop(region).convert("RGB")
            o.paste(c.resize((352,round(352*c.height/c.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,285),"Mismo recorte del borde · primero la sombra; después el tejido",font=font(17),fill="#51463b")
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    k=p.parse_args();k.out.mkdir(parents=True,exist_ok=True)
    imgs=study_patch(k.montage)
    with Image.open(k.reference) as ref:compare(ref,imgs).save(k.out/"MANTA_FLECOS_DETALLE_COMPARATIVA.jpg",quality=95,optimize=True)
