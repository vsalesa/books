#!/usr/bin/env python3
"""Local cord wrap and skin shading in separate passes."""
import argparse
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
from PIL import Image,ImageDraw,ImageFont

def ramp(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)

def pts(x):return np.asarray(x).astype(float)

def rope_pass(layers):
    src=dict(layers); before=src["Tramo visible del cordel"]
    a=np.asarray(before).copy();h,w=a.shape[:2]
    region=(slice(178,287),slice(515,744))
    yy,xx=np.mgrid[178:287,515:744]
    control=pts([(518,216),(530,205),(540,201),(549,205),(555,218),
        (562,237),(577,253),(599,263),(628,268),(659,269),(687,266),(706,257),
        (718,245),(721,227)])
    length=np.r_[0,np.cumsum(np.linalg.norm(np.diff(control,axis=0),axis=1))]
    dist=np.linspace(0,length[-1],900)
    path=CubicSpline(length,control,axis=0)(dist)
    radial,at=cKDTree(path).query(np.c_[xx.ravel(),yy.ravel()])
    at=at.reshape(xx.shape);radial=radial.reshape(xx.shape)
    tan=np.gradient(path,axis=0)
    tan/=np.linalg.norm(tan,axis=1,keepdims=True)
    along=dist[at]
    cross=(xx-path[at,0])*(-tan[at,1])+(yy-path[at,1])*tan[at,0]
    width=5.2+.45*np.sin(.028*along)
    fiber=np.cos(2*np.pi*(along/(8.7+.3*np.sin(.022*along))+cross*.071))
    shade=(171+48*np.sqrt(np.maximum(0,1-(cross/width)**2))+11*fiber
           +4*np.cos(2*np.pi*(cross*.81+.18*fiber)))/255
    gate=ramp((xx-520)/15)
    opacity=ramp((width+.65-radial)/1.28)*gate*ramp((length[-1]-along)/7)
    a[region][...,3]=np.uint8(np.round(a[region][...,3]*(1-gate)))
    thin=np.zeros_like(a);thin[region][...,:3]=np.uint8(np.clip(np.round(255*shade[:,:,None]+[5,-1,-7]),0,255))
    thin[region][...,3]=np.uint8(np.round(opacity*255))
    wrapped=Image.alpha_composite(Image.fromarray(a),Image.fromarray(thin))
    oa=np.asarray(src["Contacto del cordel en la madera"]).copy()
    oa[region][...,3]=np.uint8(np.round(oa[region][...,3]*(1-gate)))
    sh=np.zeros_like(a);sh[region][...,:3]=[70,61,51]
    contact=31*ramp((along-30)/35)*np.exp(-((cross-.68*width)/3.3)**2)*gate*ramp((10-radial)/4)
    sh[region][...,3]=np.uint8(np.round(contact))
    return {"Tramo visible del cordel":wrapped,"Contacto del cordel en la madera":Image.alpha_composite(Image.fromarray(oa),Image.fromarray(sh))}

def foot_pass(im):
    a=np.asarray(im).copy(); h,w=a.shape[:2];y,x=np.ogrid[:h,:w]
    m=Image.new("L",(w,h));d=ImageDraw.Draw(m)
    d.polygon([(1170,0),(1319,0),(1290,84),(1249,168),(1227,192),(1173,185),(1144,167),(1166,102)],fill=255)
    d.polygon([(1139,197),(1167,210),(1214,226),(1246,223),(1263,247),(1256,274),(1222,303),(1197,319),(1169,275),(1126,269),(1105,261),(1119,240)],fill=255)
    d.polygon([(904,352),(937,324),(976,307),(1015,302),(1036,325),(1029,360),(1008,388),(974,390),(940,381),(910,369)],fill=255)
    Y=a[:,:,:3]@np.array([.299,.587,.114])
    alpha=a[:,:,3]/255
    soft=np.asarray(m).astype(float)/255
    mask=gaussian_filter(soft,5)*ramp((alpha-.60)/.37)*ramp((Y-160)/38)
    norm=gaussian_filter(Y*soft,3.8)/np.maximum(.05,gaussian_filter(soft,3.8))
    # Dark on the rolling side, not scattered across the skin.
    shin_side=(1280-.34*y)
    shin=-19*np.exp(-((x-shin_side)/28)**2)*ramp((191-y)/54)
    heel=-15*np.exp(-((x-1248)/29)**2-((y-251)/69)**2)
    toe=-10*np.exp(-((y-(358+.20*(x-937)))/14)**2)*ramp((1056-x)/42)
    correction=(shin+heel+toe-.55*(Y-norm))*mask
    a[:,:,:3]=np.uint8(np.clip(np.round(a[:,:,:3].astype(float)+correction[:,:,None]),0,255))
    assert np.array_equal(a[:,:,3],np.asarray(im)[:,:,3])
    return Image.fromarray(a)

def build(path):
    with ZipFile(path) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA")) for el in reversed(stack)]
        old=Image.open(BytesIO(z.read("mergedimage.png"))).convert("RGBA")
    rope=rope_pass(layers);foot=foot_pass(dict(layers)["Pie y sandalia"])
    def compose(replace):
        out=Image.new("RGBA",old.size)
        for k,m in layers:out.alpha_composite(replace.get(k,m))
        return out
    assert np.array_equal(np.asarray(old),np.asarray(compose({})))
    a=compose(rope); b=compose({"Pie y sandalia":foot})
    for key,im in [("cordel",a),("piel",b)]:
        ys,xs=np.where(np.any(np.asarray(old)!=np.asarray(im),2))
        assert len(xs)>1200
        if key=="cordel":assert xs.min()>=515 and xs.max()<744 and ys.min()>178 and ys.max()<287
        else:assert xs.min()>875
        print(key,len(xs),xs.min(),ys.min(),xs.max(),ys.max())
    return old,a,b

def compare(ref,b,a,c):
    out=Image.new("RGB",(1510,794),"#f9f4ed")
    d=ImageDraw.Draw(out);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Dos pruebas · sujeción de la cuerda y sombreados del pie",font=font(30),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,b,a,c),("Original · referencia","Antes · estudio sepia","A · cordel bajo el borde","B · solo sombra de piel"))):
        sx=20+j*372;d.text((sx,63),label,font=font(17),fill="#3e342a")
        for sy,region,width in [(94,(0,0,*im.size),352), (306,(608,207,1014,374) if not j else (447,164,747,281),352),
                                (510,(1160,20,1800,604) if not j else (864,15,1320,434),290)]:
            v=im.crop(region).convert("RGB")
            out.paste(v.resize((width,round(width*v.height/v.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,275),"Unión al cuenco · la cuerda se mete detrás a la derecha",font=font(17),fill="#51463b")
    d.text((20,480),"Piel · quitar manchas sin confundirlas con la sombra propia",font=font(17),fill="#51463b")
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    imgs=build(a.montage)
    with Image.open(a.reference) as r:compare(r,*imgs).save(a.out/"CUERDA_Y_PIE_SEPIA_COMPARATIVA.jpg",quality=95,optimize=True)
