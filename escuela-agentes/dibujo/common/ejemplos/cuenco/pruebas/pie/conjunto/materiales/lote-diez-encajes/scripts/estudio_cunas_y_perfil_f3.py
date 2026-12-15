"""One independent pass per diagnosed change: A/F1 occlusion and F3 contour."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates, gaussian_filter

OX,OY=876,175
BOX_A=(143,181,212,230)
BOX_F3=(44,177,106,230)

def ease(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)

def byte(a): return np.uint8(np.clip(a+.5,0,255))

def rail(points,x):
    xx,yy=np.asarray(points).T
    return PchipInterpolator(xx,yy)(np.clip(x,xx[0],xx[-1]))

def sample(a,x,y):
    return np.stack([map_coordinates(a[...,k],[y-OY,x-OX],order=1,mode='nearest') for k in range(3)],-1)

def polygon(points,a):
    scale=4
    m=Image.new('L',(a.shape[1]*scale,a.shape[0]*scale))
    ImageDraw.Draw(m).polygon([((x-OX)*scale,(y-OY)*scale) for x,y in points],fill=255)
    return np.asarray(m.resize((a.shape[1],a.shape[0]),Image.Resampling.BOX),float)/255

def occlusion(a,x,y):
    # Rebuild the spatial interruption of the pale wedge; do not lower a whole strip.
    support=[(1042,385),(1048,381.7),(1054,382.4),(1060,380.4),(1061,384),
             (1057.9,389.6),(1055.2,393),(1050.2,393.3),(1045,389.4)]
    lip=[(1059.3,380.1),(1063.5,378.7),(1066,383.0),(1063.1,389.9),
         (1058.6,393.3),(1054.8,393.1),(1057.7,388.1),(1058.6,384.3)]
    p=gaussian_filter(polygon(support,a),.75)
    q=gaussian_filter(polygon(lip,a),.58)
    domain=(x>=1038)&(x<=1070)&(y>=375)&(y<=396)
    p*=domain; q*=domain
    contact=sample(a,1048.5+(x-1051)*.12,383.4+(y-385)*.22)
    contact-=((10+8*np.exp(-((x-1058)/5)**2))*ease((391-y)/5))[...,None]
    leather=sample(a,1066.4+(x-1058)*.48,376.5+(y-382)*.56)
    leather-=((14+7*ease((y-384)/8)))[...,None]
    out=a+(contact-a)*p[...,None]
    out+=(leather-out)*q[...,None]
    return out,domain

def third_toe(a,x,y):
    old=[(936,383),(941,385),(948,387),(955,389),(961,389),(969,388),(974,388)]
    new=[(936,381),(942,386),(948,389),(955,390.5),(961,390.5),(968,388.8),(972,386.9),(976,388)]
    b=rail(old,x);t=rail(new,x)
    limit=ease((x-936)/6)*ease((976-x)/6)*ease((y-377)/7)
    t=b+(t-b)*limit
    distance=t-y
    toe=sample(a,x,np.minimum(y-(t-b),b-1.6))
    take=limit*ease((distance+.4)/1.5)*ease((8-distance)/6)
    out=a+(toe-a)*take[...,None]
    # Keep the receiving plane in place. Model the meeting point only where visible.
    cut=ease((y-t+.8)/1.8)*np.exp(-((y-t-1.2)/2.4)**2)*np.exp(-((x-969.5)/6.7)**2)*limit
    out-=22*cut[...,None]
    domain=(x>936)&(x<976)&(y>377)&(y<395)
    out[~domain]=a[~domain]
    return out,domain

def panel(pics,labels,box,scale,ncols):
    w,h=(box[2]-box[0])*scale,(box[3]-box[1])*scale
    p=Image.new('RGB',(ncols*w,((len(pics)+ncols-1)//ncols)*(h+20)),'#f8f2eb')
    for i,(pic,title) in enumerate(zip(pics,labels)):
        left,top=(i%ncols)*w,(i//ncols)*(h+20)
        ImageDraw.Draw(p).text((left+6,top+4),title,fill='#38291f')
        p.paste(pic.crop(box).resize((w,h),Image.Resampling.LANCZOS),(left,top+20))
    return p

def mark_red(before,after):
    a=np.asarray(after).copy()
    mask=np.max(abs(a.astype(float)-np.asarray(before,float)),axis=-1)>=6
    a[mask]=byte(.30*a[mask]+.70*np.array([251,32,28]))
    return Image.fromarray(a)

def main():
    before,ref,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB'); a=np.asarray(b,float)
    yy,xx=np.indices(a.shape[:2],dtype=float); x,y=xx+OX,yy+OY
    raw=np.asarray(Image.open(ref).convert('RGB'))
    source=Image.fromarray(np.stack([map_coordinates(raw[...,k],[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy],order=1) for k in range(3)],-1))
    w1,m1=occlusion(a,x,y);w2,m2=third_toe(a,x,y)
    assert not np.any(m1&m2)
    one,two=byte(w1),byte(w2)
    for pic,mask in [(one,m1),(two,m2)]: assert np.array_equal(pic[~mask],byte(a)[~mask])
    i1,i2=map(Image.fromarray,(one,two))
    key='PIE_CUNA_A_PERFIL_F3'
    i1.save(out/f'{key}_974.png');i2.save(out/f'{key}_975.png')
    for pic,box,title,label in [(i1,BOX_A,'974','A_F1'),(i2,BOX_F3,'975','F3')]:
        panel([source,b,pic,mark_red(b,pic),Image.blend(source,b,.5),Image.blend(source,pic,.5)],
              ['Original','973',title,'Red vs 973','Original / 973 (50%)',f'Original / {title} (50%)'],box,4,3).save(out/f'{key}_{label}.jpg',quality=95)
    panel([source,b,i1,i2,Image.blend(source,i1,.5),Image.blend(source,i2,.5)],
          ['Original','973','974: A/F1','975: F3','Original / 974 (50%)','Original / 975 (50%)'],(0,0,b.width,b.height),1,3).save(out/f'{key}_PIE.jpg',quality=94)
    for n,z in [('974',one),('975',two)]:
        diff=np.max(abs(z.astype(float)-a),axis=-1)
        print(n,int((diff>0).sum()),int((diff>=6).sum()))
    for px,py in [(1056,388),(1053,387),(1048,385),(957,389),(969,388),(958,394)]:
        win=(abs(x-px)<=2)&(abs(y-py)<=2)
        print(px,py,[round(float(np.median(v[win]@np.array([.213,.715,.072]))),1) for v in (a,np.asarray(source),one,two)])

if __name__=='__main__':main()
