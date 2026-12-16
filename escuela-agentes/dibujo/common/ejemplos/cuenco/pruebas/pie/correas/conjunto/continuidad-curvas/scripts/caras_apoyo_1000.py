"""One study with two receiver planes, not two highlights.
Usage: python caras_apoyo_1000.py ORIGINAL.png SELECCION_999_ESTUDIO.png OUT
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter,map_coordinates
from pares_apoyo_999 import diagnostic, Z

def path(a,t):
    x,y=np.array(a,dtype=float).T
    return PchipInterpolator(x,y)(np.clip(t,min(x),max(x)))
def s(v):
    u=np.clip(v,0,1);return u*u*(3-2*u)
def byte(a):
    return np.uint8(np.rint(np.clip(a,0,255)))
def resample(img,y,x):
    return np.stack([map_coordinates(img[...,j].astype(float),(y,x),order=1,mode='nearest') for j in range(3)],-1)

# Existing legible material nearby in the study, not copied from the original.
# Receiver vs turn separated at a normalized abscissa on each swept section.
# The proposed boundaries are bounded hypotheses informed by the diagnostic.
DATA={
 'B4':([[1178,352],[1185,353],[1192,352],[1202,349],[1214,347]],
       [[1178,359],[1185,361],[1192,360],[1202,358],[1214,355]],
       (1187,353,363),(1178,1185,1208,1214),.84),
 'D4':([[1249,329],[1257,327],[1265,326],[1273,324],[1282,322]],
       [[1249,338],[1257,337],[1265,335],[1273,333],[1282,330]],
       (1252,330,340),(1249,1257,1273,1282),.86)
}
def run(ref,study,dest):
    dest=Path(dest);dest.mkdir(exist_ok=True,parents=True)
    bimg=Image.open(study).convert('RGB');b=np.asarray(bimg);assert b.shape==(259,434,3)
    y,x=np.indices((259,434),dtype=float);X=x+876;Y=y+175
    raw=np.asarray(Image.open(ref).convert('RGB'))
    reg=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(byte(resample(raw,*reg)))
    ob=np.asarray(o.convert('L'),dtype=float)
    canvas=b.astype(float)
    smooth=gaussian_filter(canvas,sigma=(1.15,1.15,0))
    regions={};markers=np.zeros_like(canvas)
    for k,(top,bottom,donor,(left,begin,end,right),strength) in DATA.items():
        t=path(top,X);v=path(bottom,X);spacing=v-t
        assert np.min(spacing)>0
        u=(Y-t)/spacing
        side=s((X-left)/(begin-left))*s((right-X)/(right-end))
        # Two separate surface fits from beside the junction: a plane, then its turn.
        # Build a broad upper surface with the source luminance slope, preserve the
        # study's high frequency structure, and build the lower face separately.
        dx,dy0,dy1=donor
        u0=np.clip(u,0,1);ud=np.clip((u-1)/.75,0,1)
        donor_a=resample(smooth,dy0-175+(dy1-dy0)*u0,np.full(u.shape,dx-876))
        donor_b=resample(smooth,dy1-175+1+4*ud,np.full(u.shape,dx-876))
        # Soft mixing at the turn, not an added outline.
        lip=s((u-.82)/.32)
        source=donor_a*(1-lip[...,None])+donor_b*lip[...,None]
        shape=s((u+.05)/.23)*s((1.53-u)/.48)*side*strength
        if k=='D4':
            # Leave outside-background region intact; the receiver ends on the sole.
            shape*=s((path([[1249,343],[1265,339],[1275,335],[1282,331]],X)-Y)/2.75)
        regions[k]=shape>0
        if k=='D4':assert not np.any(regions['B4']&regions[k])
        amount=np.clip(source-smooth,-35,31)
        canvas+=shape[...,None]*amount
        mask_a=(shape>.25)&(u<1);mask_b=(shape>.25)&(u>=1)
        markers[mask_a]=[239,181,70]
        markers[mask_b]=[130,79,159]
    n=byte(canvas);after=Image.fromarray(n)
    after.save(dest/'APOYOS_1000_ESTUDIO.png')
    touched=np.any(n!=b,axis=-1)
    assert not np.any(touched&~(regions['B4']|regions['D4']))
    assert np.array_equal(n[Y<328],b[Y<328]) or not np.any(touched[(X<1235)&(Y<328)])
    assert np.array_equal(n[(X>1240)&(Y<315)],b[(X>1240)&(Y<315)])
    red=np.asarray(after.convert('L').convert('RGB')).copy();red[touched]=(235,30,44)
    layer=np.array(after.convert('L').convert('RGB'),dtype=float)
    active=np.any(markers>0,axis=-1);layer[active]=.3*layer[active]+.7*markers[active]
    ims=(o,bimg,after,Image.fromarray(red),Image.blend(o,after,.5),Image.fromarray(byte(layer)))
    for k,box in {'PIE':(876,175,1310,434),'B4':(1168,326,1222,372),'D4':(1244,312,1294,353)}.items():
        l,t,r,bot=box;z=1 if k=='PIE' else 4;w=max((r-l)*z,156);h=(bot-t)*z
        panel=Image.new('RGB',(3*w+32,2*(h+25)+8),'#f4f0e9')
        f=ImageFont.truetype('DejaVuSans.ttf',14);dr=ImageDraw.Draw(panel)
        for i,(im,lab) in enumerate(zip(ims,('Original','999','1000','Red vs 999','Original / 1000 50%','Receiver and turn'))):
           xx=8+i%3*(w+8); yy=4+i//3*(h+25)
           dr.text((xx,yy),k+' '+lab,fill='#232323',font=f)
           pic=im.crop((l-876,t-175,r-876,bot-175));panel.paste(pic.resize((pic.width*z,pic.height*z),Image.Resampling.NEAREST),(xx,yy+22))
        panel.save(dest/f'APOYOS_1000_{k}.jpg',quality=84)
    with (dest/'apoyos_1000.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['id','image','x','positive_y','negative_y','vertical_separation_px'])
        for k in DATA:
            steps,limits,_=Z[k]
            for label,im,lim in [('original',ob,limits[0]),('999',np.asarray(bimg.convert('L'),dtype=float),limits[1]),('1000',np.asarray(after.convert('L'),dtype=float),limits[1])]:
                for st in steps:
                    p,n,_=diagnostic(im,st,*lim);wr.writerow([k,label,st,p,n,n-p if p is not None else None])
    print('Changed vs 999:',touched.sum(),{k:int((v&touched).sum()) for k,v in regions.items()})
if __name__=='__main__':run(*sys.argv[1:])
