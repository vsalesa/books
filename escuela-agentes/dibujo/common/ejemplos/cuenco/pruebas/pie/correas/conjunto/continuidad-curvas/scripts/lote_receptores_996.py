"""One study with three independently measured edges. No reference pixels copied.
Usage: python lote_receptores_996.py ORIGINAL.png ENCAJES_992_ESTUDIO.png OUT
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d,map_coordinates

# axis, station knots and approved bounded movement, expected edge positions, sign.
# Start/end zero; controls decouple upper vs lower edges of C.
CONFIG={
'A4':('x',[328,332,338,344,350,362,366],[0,2,4,3,1,1,0],[1106,1108,1111,1114,1116,1115,1114],1),
'C1':('y',[1140,1143,1149,1158,1164,1170,1176],[0,1.3,1,0,0,-1.2,0],[176,178,182,187,189,192,195],-1),
'C2':('y',[1144,1151,1163,1176,1183,1195,1202,1208],[0,1.1,1.6,.7,1,.6,1,0],[205,210,214,220,224,228,231,233],1)
}
BOX={'A4':(1093,327,1136,380),'C1':(1136,175,1192,220),'C2':(1140,195,1221,249)}
def run(ref,study,dest):
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
    b=np.asarray(Image.open(study).convert('RGB'));assert b.shape==(259,434,3)
    y,x=np.indices((259,434),dtype=float)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
    gray=np.asarray(Image.fromarray(b).convert('L'),dtype=float)
    output=b.copy()
    stage=[]
    hit=np.zeros(b.shape[:2],bool)
    for k,(axis,knots,moves,expected,sign) in CONFIG.items():
        field=PchipInterpolator(knots,moves);guide=PchipInterpolator(knots,expected); counts=0; rawrows=[]
        for station in range(knots[0]+1,knots[-1]):
            st=station-(175 if axis=='x' else 876)
            offset=876 if axis=='x' else 175
            g=sign*np.gradient(gaussian_filter1d(gray[st,:] if axis=='x' else gray[:,st],1.1))
            p0=int(round(float(guide(station))))-offset
            pmin=max(p0-3,3);pmax=p0+4
            if pmax<=pmin:continue
            pp=pmin+int(np.argmax(g[pmin:pmax]))
            # Reject if the searched transition is faint or sits on the crop boundary.
            if pp<4 or g[pp]<9:continue
            line=(b[st,:] if axis=='x' else b[:,st]).astype(float)
            direction=1 if sign==1 else -1
            near=np.array([pp-i*direction for i in (2,3,4)])
            far=np.array([pp+i*direction for i in (2,3,4)])
            if min(near.min(),far.min())<0 or max(near.max(),far.max())>=len(line):continue
            f=np.median(line[near],axis=0); bg=np.median(line[far],axis=0)
            vec=f-bg
            if vec@vec<420:continue
            w=np.arange(max(0,pp-7),min(len(line),pp+8))
            rgb=line[w]; alpha=np.clip((rgb-bg)@vec/(vec@vec),0,1)
            shift=float(field(station))
            moved=np.interp(w-shift,w,alpha)
            weight=np.clip((6.5-np.abs(w-pp))/2,0,1)
            new=np.uint8(np.rint(np.clip(rgb+((moved-alpha)*weight)[:,None]*vec,0,255)))
            idx=(st,w) if axis=='x' else (w,st)
            if np.any(hit[idx]):raise ValueError('Two edges overlap')
            output[idx]=new;hit[idx]=True
            counts+=int(np.sum(np.any(new!=rgb,axis=1)))
            g2=sign*np.gradient(gaussian_filter1d(np.asarray(Image.fromarray(output).convert('L'),dtype=float)[st,:] if axis=='x' else np.asarray(Image.fromarray(output).convert('L'),dtype=float)[:,st],1.1))
            pnew=pp-3+int(np.argmax(g2[pp-3:pp+6]))
            rawrows.append((k,axis,station,pp+offset,pnew+offset,round(shift,3)))
        stage.extend((*row,counts) for row in rawrows)
    diff=np.any(output!=b,axis=-1);assert not np.any(diff & ~hit);assert np.array_equal(output[90:,350:],b[90:,350:])
    n=Image.fromarray(output);n.save(dest/'RECEPTORES_996_ESTUDIO.png')
    with (dest/'receptores_996.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['id','axis','station','before','after','coverage_motion','changed_pixels_zone']);wr.writerows(stage)
    before=Image.fromarray(b);red=np.asarray(n.convert('L').convert('RGB')).copy();red[diff]=(236,33,45)
    imgs=(o,before,n,Image.fromarray(red),Image.blend(o,n,.5))
    for k,box in {'PIE':(876,175,1310,434),**BOX}.items():
        l,t,r,bot=box;z=1 if k=='PIE' else 3;w=max((r-l)*z,155);h=(bot-t)*z
        panel=Image.new('RGB',(3*w+32,2*(h+25)+8),'#f4f0e9')
        f=ImageFont.truetype('DejaVuSans.ttf',14);d=ImageDraw.Draw(panel)
        for i,(im,lab) in enumerate(zip(imgs,('Original','992','996','Red vs 992','Original / 996 50%'))):
           xx=8+i%3*(w+8); yy=4+i//3*(h+25)
           d.text((xx,yy),k+' '+lab,fill='#232323',font=f)
           pic=im.crop((l-876,t-175,r-876,bot-175));panel.paste(pic.resize((pic.width*z,pic.height*z),Image.Resampling.NEAREST),(xx,yy+22))
        panel.save(dest/f'RECEPTORES_996_{k}.jpg',quality=84)
    print('Changed pixels:',int(diff.sum()))
if __name__=='__main__':run(*sys.argv[1:])
