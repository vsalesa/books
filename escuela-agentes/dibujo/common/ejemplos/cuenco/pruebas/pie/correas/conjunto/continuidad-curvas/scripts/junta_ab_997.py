"""One study with B1 lower lip and A4 continuous occluding face.
Usage: python junta_ab_997.py ORIGINAL.png ENCAJES_992_ESTUDIO.png OUT
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d,map_coordinates

def curve(values,t):
    xs,ys=np.array(values,dtype=float).T
    return PchipInterpolator(xs,ys)(np.clip(t,min(xs),max(xs)))

def smooth(t):
    t=np.clip(t,0.,1.);return t*t*(3.-2.*t)

def ramp(s,softness):
    return smooth((s+softness)/(2*softness))

def byte(a):
    return np.uint8(np.rint(np.clip(a,0,255)))

def run(ref,study,dest):
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
    b=np.asarray(Image.open(study).convert('RGB'));assert b.shape==(259,434,3)
    y,x=np.indices((259,434),dtype=float)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
    X=x+876;Y=y+175
    # B1: reference support for the lower edge at x1110..1132. Distinct from the
    # upper edge and from the width correction tested farther along B3.
    lb=curve([(1106,311),(1112,313),(1118,313),(1122,314),(1128,316),(1132,319),(1136,320)],X)
    mb=curve([(1108,0),(1112,0),(1118,.7),(1124,2.4),(1127,2.1),(1132,0),(1136,0)],X)
    wa=(ramp(lb+mb-Y,1.3)-ramp(lb-Y,1.3))
    # A4: use the visible course of the leading A face across the junction and
    # down to just before the seat. The hidden section is not extrapolated.
    edge=curve([(285,1080),(294,1084),(303,1089),(309,1094),(315,1098),(321,1101),(327,1105),(333,1108),
                (339,1112),(345,1115),(351,1116),(360,1116),(369,1113)],Y)
    extra=curve([(286,0),(293,1),(303,6),(309,8),(315,8.5),(323,7.5),(334,6),(344,3.8),(352,1),(362,0),(369,0)],Y)
    # First render the B edge as a narrow extension of existing sampled leather.
    # No dark stroke is appended and no unrelated receiver value is changed.
    srcY=np.minimum(Y-mb,lb-1.6)-175
    atex=np.stack([map_coordinates(b[...,j],(srcY,x),order=1) for j in range(3)],-1).astype(float)
    bv=b.astype(float)
    with_b=bv + wa[...,None]*(atex-bv)
    # Move the A occluding front independently and keep it above B.
    # Sample inside existing A and fade toward the unchanged inner face.
    aa0=ramp(edge-X,1.5);aa1=ramp(edge+extra-X,1.5)
    inside=aa1-aa0
    sourceX=np.minimum(X-extra,edge-1.8)-876
    a=np.stack([map_coordinates(b[...,j],(y,sourceX),order=1) for j in range(3)],-1).astype(float)
    # The moved front includes a narrow, bounded roll of the leather face,
    # derived from new distance to edge; no old dark border left outside A.
    roll=1-.075*np.exp(-((X-edge-extra+.15)/1.8)**2)
    a*=roll[...,None]
    n=byte(with_b+inside[...,None]*(a-with_b))
    diff=np.any(n!=b,axis=-1)
    assert not np.any(diff & ((X<1078)|(X>1140)|(Y<286)|(Y>366)))
    assert not np.any(diff & ((Y>=368)|(X>=1220)))
    after=Image.fromarray(n)
    after.save(dest/'JUNTA_997_ESTUDIO.png')
    base=Image.fromarray(b)
    trace=np.asarray(after.convert('L').convert('RGB')).copy();trace[diff]=(236,33,45)
    planes=np.asarray(o.convert('L').convert('RGB')).astype(float)*.55+.45*255
    body=(inside>.4); lip=(wa>.32)&~body
    planes[body]=(.28*planes[body]+.72*np.array([115,74,164]))
    planes[lip]=(.28*planes[lip]+.72*np.array([235,164,45]))
    ims=(o,base,after,Image.fromarray(trace),Image.blend(o,after,.5),Image.fromarray(byte(planes)))
    for k,box in {'PIE':(876,175,1310,434),'AB':(1075,269,1145,369)}.items():
        l,t,r,bot=box;z=1 if k=='PIE' else 3;w=(r-l)*z;h=(bot-t)*z
        panel=Image.new('RGB',(3*w+32,2*(h+25)+8),'#f4f0e9')
        f=ImageFont.truetype('DejaVuSans.ttf',14);d=ImageDraw.Draw(panel)
        for i,(im,lab) in enumerate(zip(ims,('Original','992','997','Red vs 992','Original / 997 50%','A purple / B amber'))):
           xx=8+i%3*(w+8); yy=4+i//3*(h+25)
           d.text((xx,yy),k+' '+lab,fill='#232323',font=f)
           pic=im.crop((l-876,t-175,r-876,bot-175));panel.paste(pic.resize((pic.width*z,pic.height*z),Image.Resampling.NEAREST),(xx,yy+22))
        panel.save(dest/f'JUNTA_997_{k}.jpg',quality=84)
    with (dest/'junta_997.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['id','station','axis','original_candidate','study992_gradient','study997_gradient'])
        imgs=[np.asarray(z.convert('L'),dtype=float) for z in ims[:3]]
        for k,axis,at in [('A4','x',[(309,1110),(321,1115),(330,1118),(342,1120),(348,1120),(363,1118)]),
                        ('B1','y',[(1114,314),(1118,314),(1120,317),(1124,318),(1128,318),(1132,319)])]:
            for st,orig in at:
                vals=[]
                cx=orig if k=='B1' else float(edge[st-175,0]);rr=10 if k=='A4' else 5
                ox=876 if axis=='x' else 175
                lo=int(cx-rr)-ox;hi=int(cx+rr+1)-ox
                for pic in imgs[1:]:
                    arr=pic[st-175,lo:hi] if axis=='x' else pic[lo:hi,st-876]
                    gradient=np.gradient(gaussian_filter1d(arr,1.1))
                    if k=='A4' and st==309:gradient=-gradient
                    vals.append(int(np.argmax(gradient[2:-2]))+lo+ox+2)
                wr.writerow([k,st,axis,orig,*vals])
    changed_b=np.any(byte(with_b)!=b,axis=-1)
    changed_a=np.any(n!=byte(with_b),axis=-1)
    print('changed vs 992:',diff.sum(),'A4:',changed_a.sum(),'B1:',changed_b.sum(),'overlap:',(changed_a&changed_b).sum())
if __name__=='__main__':run(*sys.argv[1:])
