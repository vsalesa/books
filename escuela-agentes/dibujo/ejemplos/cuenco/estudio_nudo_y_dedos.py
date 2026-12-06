#!/usr/bin/env python3
"""Revise cord A and isolate skin cleaning from toe modeling."""
import argparse
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
from PIL import Image,ImageDraw,ImageFont
from estudio_cuerda_pie_sepia import rope_pass,ramp

def knot(layers):
    change=rope_pass(layers)
    key="Tramo visible del cordel"; old=change[key]
    a=np.asarray(old).copy();h,w=a.shape[:2];y,x=np.ogrid[:h,:w]
    darkness=17*ramp((x-535)/24)*ramp((745-x)/22)*ramp((y-195)/22)*ramp((287-y)/18)
    a[:,:,:3]=np.clip(a[:,:,:3].astype(float)-darkness[:,:,None],0,255).astype('uint8')
    plate=Image.fromarray(a)
    for path,width,bright in [([(553,216),(545,221),(546,231),(555,241),(565,246),(574,250)],3.8,148),
        ([(538,224),(547,223),(554,226),(563,231),(561,240),(557,243),(560,248)],3.5,169)]:
        path=np.array(path,dtype=float)
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
        t=np.linspace(0,s[-1],270);line=CubicSpline(s,path,axis=0)(t)
        yy,xx=np.mgrid[208:260,530:580]
        distance,k=cKDTree(line).query(np.c_[xx.ravel(),yy.ravel()])
        k=k.reshape(xx.shape);distance=distance.reshape(xx.shape)
        alpha=ramp((width+.7-distance)/1.4)*ramp(t[k]/2.2)*ramp((s[-1]-t[k])/2.3)
        tone=bright+29*np.sqrt(np.maximum(0,1-(distance/width)**2))+7*np.cos(2*np.pi*(t[k]/6.6+distance*.092))
        b=np.zeros((h,w,4),dtype='uint8')
        b[208:260,530:580,:3]=np.clip(tone[:,:,None]+[5,-1,-8],0,255).astype('uint8')
        b[208:260,530:580,3]=np.round(alpha*255).astype('uint8')
        plate=Image.alpha_composite(plate,Image.fromarray(b))
    change[key]=plate
    return change

def picture(im,delta):
    a=np.asarray(im).copy()
    a[:,:,:3]=np.clip(np.round(a[:,:,:3].astype(float)+delta[:,:,None]),0,255).astype('uint8')
    return Image.fromarray(a)

def foot(im):
    a=np.asarray(im).copy();h,w=a.shape[:2];y,x=np.ogrid[:h,:w]
    Y=a[:,:,:3]@np.array([.299,.587,.114])
    m=Image.new("L",(w,h));d=ImageDraw.Draw(m)
    d.polygon([(1139,197),(1167,210),(1214,226),(1246,223),(1263,247),(1256,274),(1222,303),(1197,319),(1169,275),(1126,269),(1105,261),(1119,240)],fill=255)
    d.polygon([(1170,0),(1319,0),(1290,84),(1249,168),(1227,192),(1173,185),(1144,167),(1166,102)],fill=255)
    skin=gaussian_filter(np.asarray(m)/255.,4)*ramp((a[:,:,3]/255.-.73)/.23)*ramp((Y-167)/33)
    fine=Y-gaussian_filter(Y,2.1)
    cleaned=picture(im,-.75*skin*fine)
    # From the little toe to the big toe: centres and axes differ. Midtones are restrained.
    toe_delta=np.zeros((h,w))
    for cx,cy,r1,r2,slope,nx,ny,nw,nh in [
        (918,345,11,8,.35,915,344,4.0,2.9),(935,354,12,10,.42,932,353,4.3,3.8),
        (954,365,13,11,.48,951,366,4.7,4.1),(975,373,14,12,.43,972,376,5.4,4.4),
        (1002,380,17,13,.38,1001,384,7.2,5.0)]:
        u=(x-cx);v=(y-cy)-slope*u
        shape=(u/r1)**2+(v/r2)**2
        rolled=-6.1*np.exp(-((v-r2*.58)/(r2*.46))**2)*ramp((1.1-shape)/.45)
        nail=((x-nx)/nw)**2+(((y-ny)-.18*(x-nx))/nh)**2
        # A soft highlight on the plate and a short shadow at the visible cuticle, not an outline.
        nail_light=10.4*np.exp(-nail)*ramp((1.6-nail)/.7)
        nail_bed=-5.3*np.exp(-((x-nx+.45)/nw)**2-((y-ny+nh*.69)/(nh*.48))**2)
        toe_delta+=rolled+nail_light+nail_bed
    for cx,cy,w0,h0,slope in [(926,352,2.0,5.2,.65),(945,361,2.1,6.0,.62),(964,372,2.15,6.2,.58),(987,383,2.2,6.2,.48)]:
        u=x-cx;v=y-cy
        toe_delta-=10.2*np.exp(-((u+.42*v)/w0)**2-(v/h0)**2)*ramp((v+h0)/h0)
    toe_mask=ramp((x-899)/8)*ramp((1031-x)/7)*ramp((y-333)/11)*ramp((399-y)/8)
    toe_mask*=ramp((a[:,:,3]/255.-.65)/.27)*ramp((Y-145)/36)
    toes=picture(cleaned,np.clip(toe_delta,-13,9)*toe_mask)
    assert np.array_equal(a[:,:,3],np.asarray(toes)[:,:,3])
    ys,xs=np.where(np.any(np.asarray(cleaned)!=np.asarray(toes),2))
    assert len(xs)>1200 and xs.min()>899 and xs.max()<1031 and ys.min()>333 and ys.max()<399
    print("toes",len(xs),(xs.min(),ys.min(),xs.max(),ys.max()))
    return cleaned,toes

def build(path):
    with ZipFile(path) as z:
        stack=list(ET.fromstring(z.read("stack.xml")).find("stack"))
        layers=[(el.get("name"),Image.open(BytesIO(z.read(el.get("src")))).convert("RGBA")) for el in reversed(stack)]
        old=Image.open(BytesIO(z.read("mergedimage.png"))).convert("RGBA")
    previous=rope_pass(layers); tied=knot(layers)
    clean,toes=foot(dict(layers)["Pie y sandalia"])
    def compose(replace):
        out=Image.new("RGBA",old.size)
        for k,m in layers:out.alpha_composite(replace.get(k,m))
        return out
    before=compose(previous)
    knots_only=compose(tied)
    cup=dict(layers)["Cuenco"]
    ca=np.asarray(cup); cy,cx=np.ogrid[:ca.shape[0],:ca.shape[1]]
    body=-22*np.exp(-((cx-479-.13*(cy-320))/105)**2)*ramp((cy-242)/100)
    neck=-12*np.exp(-((cx-626)/72)**2-((cy-(274-.0006*(cx-632)**2))/11)**2)
    cup_layer=picture(cup,(body+neck)*ramp((ca[:,:,3]/255.-.55)/.43))
    assert np.array_equal(ca[:,:,3],np.asarray(cup_layer)[:,:,3])
    tied["Cuenco"]=cup_layer
    a=compose(tied)
    cleanfull=compose({**tied,"Pie y sandalia":clean})
    b=compose({**tied,"Pie y sandalia":toes})
    ys,xs=np.where(np.any(np.asarray(knots_only)!=np.asarray(before),2))
    assert xs.min()>520 and xs.max()<744 and ys.min()>178 and ys.max()<287
    print("rope",len(xs))
    yy,xx=np.where(np.any(np.asarray(a)!=np.asarray(knots_only),2))
    print("cup",len(xx));return before,a,cleanfull,b

def compare(ref,b,a,clean,c):
    out=Image.new("RGB",(1510,885),"#f9f4ed")
    d=ImageDraw.Draw(out);font=lambda n:ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",n)
    d.text((20,14),"Cuenco y pie · el contraste no va en el mismo sitio",font=font(30),fill="#322a22")
    for j,(im,label) in enumerate(zip((ref,b,a,c),("Original · referencia","Antes · la opción A","A · lazada y claroscuro","B · piel y dedos"))):
        sx=20+j*372;d.text((sx,63),label,font=font(17),fill="#3e342a")
        for sy,region,width in [(90,(0,0,*im.size),352), (294,(608,207,1014,374) if not j else (447,164,747,281),352),
                                (487,(1160,258,1800,604) if not j else (864,181,1320,434),290),
                                (688,(1160,450,1540,621) if not j else (878,306,1064,399),328)]:
            if j==2 and sy in (487,688):im=clean
            v=im.crop(region).convert("RGB")
            out.paste(v.resize((width,round(width*v.height/v.width)),Image.Resampling.LANCZOS),(sx,sy))
    d.text((20,265),"Cuenco · nudo de la lazada y sombras más profundas en la madera",font=font(17),fill="#51463b")
    d.text((20,456),"Empeine · en A y B se atenúa el rayado sin añadir sombra amplia",font=font(17),fill="#51463b")
    d.text((20,659),"Dedos · A sin sombreado nuevo, B con uniones y uñas modeladas",font=font(17),fill="#51463b")
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("montage",type=Path)
    p.add_argument("--reference",required=True,type=Path);p.add_argument("--out",required=True,type=Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    imgs=build(a.montage)
    with Image.open(a.reference) as r:compare(r,*imgs).save(a.out/"CUERDA_Y_PIE_SEPIA_COMPARATIVA.jpg",quality=95,optimize=True)
