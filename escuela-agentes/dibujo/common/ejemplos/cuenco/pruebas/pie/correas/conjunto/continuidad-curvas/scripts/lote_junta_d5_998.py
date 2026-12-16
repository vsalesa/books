"""One study with one continuous A face, a connected B seat, and an isolated skin patch.
Usage: python lote_junta_d5_998.py ORIGINAL.png ENCAJES_992_ESTUDIO.png OUT
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d,map_coordinates

def path(points,t):
    a,b=np.array(points,dtype=float).T
    return PchipInterpolator(a,b)(np.clip(t,a[0],a[-1]))
def smooth(t):
    t=np.clip(t,0.,1.);return t*t*(3.-2.*t)
def byte(a):
    return np.uint8(np.rint(np.clip(a,0,255)))
def resample(img,y,x):
    return np.stack([map_coordinates(img[...,j].astype(float),(y,x),order=1,mode='nearest') for j in range(3)],-1)
def lum(img):
    return np.asarray(img.convert('L'),dtype=float)
def run(ref,study,dest):
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
    bimg=Image.open(study).convert('RGB');b=np.asarray(bimg);assert b.shape==(259,434,3)
    y,x=np.indices((259,434),dtype=float);X=x+876;Y=y+175
    raw=np.asarray(Image.open(ref).convert('RGB'))
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(byte(resample(raw,*m)))
    # B behind A. Its lower edge stays attached at the visible starting point.
    lower=path([(1095,311),(1103,310.5),(1111,312),(1118,313),(1124,314.5),(1132,319),(1136,320)],X)
    down=path([(1095,0),(1102,.8),(1111,.6),(1118,.7),(1124,2.1),(1132,0),(1136,0)],X)
    bmask=1-smooth(abs(Y-lower-down)/7.)
    backing=resample(b,y-down*bmask,x)
    # A's whole visible right face maps old edge to the new one. The map is
    # monotone and one-to-one; the old transition is not left below a new strip.
    edge=path([(285,1080),(294,1084),(303,1089),(309,1094),(315,1098),(321,1101),(327,1105),(333,1108),
                (339,1112),(345,1115),(351,1116),(360,1116),(369,1113)],Y)
    d=path([(286,0),(294,1),(303,4),(309,6),(317,7),(325,6.6),(334,5),(344,3),(352,1),(362,0)],Y)
    newedge=edge+d
    wleft=26.;wright=11.
    tx=X-newedge
    left=smooth((X-(edge-wleft))/(wleft+d))
    right=1-smooth(tx/wright)
    blend=np.where(tx<=0,left,right)
    sx=x-d*blend
    assert np.min(np.diff(sx,axis=1))>0, 'folded scanline'
    composed=resample(backing,y,sx)
    # D5: interpolate along the same skin plane, roughly parallel to the
    # observed diagonal edge, instead of raising the values of the whole patch.
    # x>=1271, the near-contact strip, is intentionally held.
    yy0,yy1=263.0,276.0
    q0=resample(b,np.full(y.shape,yy0-175),x+.32*(yy0-Y))
    q1=resample(b,np.full(y.shape,yy1-175),x+.32*(yy1-Y))
    ratio=np.clip((Y-yy0)/(yy1-yy0),0,1)
    reconstructed=q0*(1-ratio[...,None])+q1*ratio[...,None]
    radial=((X-1266.2)/5.5)**2+((Y-269.6)/5.0)**2
    coverage=.76*(1-smooth(radial))*smooth((1271-X)/1.7)
    a=byte(composed+coverage[...,None]*(reconstructed-composed))
    sD=(X>=1240)&(Y>=245)
    assert np.array_equal(a[sD&(coverage==0)],b[sD&(coverage==0)]),'D5 contact changed'
    assert np.array_equal(a[(X>=1271)&(Y>=240)],b[(X>=1271)&(Y>=240)])
    n=Image.fromarray(a); n.save(dest/'JUNTA_998_ESTUDIO.png')
    diff=np.any(a!=b,axis=-1);red=np.asarray(n.convert('L').convert('RGB')).copy();red[diff]=(233,33,45)
    imgs=(o,bimg,n,Image.fromarray(red),Image.blend(o,n,.5))
    for k,box in {'PIE':(876,175,1310,434),'AB':(1070,272,1147,369),'D5':(1248,251,1290,291)}.items():
        l,t,r,bot=box;z=1 if k=='PIE' else 3;w=max((r-l)*z,156);h=(bot-t)*z
        panel=Image.new('RGB',(3*w+32,2*(h+25)+8),'#f4f0e9')
        f=ImageFont.truetype('DejaVuSans.ttf',14);dr=ImageDraw.Draw(panel)
        for i,(im,lab) in enumerate(zip(imgs,('Original','992','998','Red vs 992','Original / 998 50%'))):
           xx=8+i%3*(w+8); yy=4+i//3*(h+25)
           dr.text((xx,yy),k+' '+lab,fill='#232323',font=f)
           pic=im.crop((l-876,t-175,r-876,bot-175));panel.paste(pic.resize((pic.width*z,pic.height*z),Image.Resampling.NEAREST),(xx,yy+22))
        panel.save(dest/f'JUNTA_998_{k}.jpg',quality=84)
    with (dest/'junta_998.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['id','station','axis','original_candidate','study992','study998','measurement'])
        ls=[lum(q) for q in imgs[:3]]
        for k,axis,at in [('A4','x',[(309,1110),(321,1115),(330,1118),(342,1120),(348,1120),(363,1118)]),
                        ('B1','y',[(1114,314),(1118,314),(1120,317),(1124,318),(1128,318),(1132,319)])]:
            for st,orig in at:
                vals=[]
                cx=orig if k=='B1' else float(edge[st-175,0]);rr=10 if k=='A4' else 5
                ox=876 if axis=='x' else 175
                lo=int(cx-rr)-ox;hi=int(cx+rr+1)-ox
                for pic in ls[1:]:
                    arr=pic[st-175,lo:hi] if axis=='x' else pic[lo:hi,st-876]
                    gradient=np.gradient(gaussian_filter1d(arr,1.1))
                    if k=='A4' and st==309:gradient=-gradient
                    vals.append(int(np.argmax(gradient[2:-2]))+lo+ox+2)
                wr.writerow([k,st,axis,orig,*vals,'selected transition, px'])
        for px,py in [(1263,269),(1266,269),(1267,271),(1271,269),(1266,274)]:
            v=[round(float(np.median(q[py-176:py-173,px-877:px-874])),1) for q in ls]
            wr.writerow(['D5',py,px,*v,'3x3 luminance median'])
    print('changed vs 992:',diff.sum(),'D5:',(diff&sD).sum(), 'intersections:',((down*bmask>.1)&(d*blend>.1)).sum())
if __name__=='__main__':run(*sys.argv[1:])
