"""One study render; keep all reference pixels out of the result.
python lote_perfiles_988.py ORIGINAL.png PIE_CURVAS_B2_D5_ESTUDIO.png OUTPUT_DIR
"""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d, map_coordinates

OX, OY = 876, 175
LUMA = np.array([.213, .715, .072])

def ease(x):
    z = np.clip(x, 0, 1)
    return z*z*(3-2*z)

def warp(a, sy, sx):
    return np.stack([map_coordinates(a[...,k], (sy-OY,sx-OX), order=1, mode='nearest') for k in range(3)], -1)

def b1(a,x,y):
    # Reconnect exposed skin under the emergence of B; preserve the primary upper junction.
    low_edge = 308.4 + .13 * (x - 1113)
    core = ease((x-1108)/3)*ease((1121-x)/4)
    t = y-low_edge
    w = core*ease((t-.1)/1.4)*ease((5.5-t)/2.2)
    proto = warp(a,y+3.9,x)
    # Limit this to the detached dark remnant, not adjacent highlights or the real edge.
    w *= .76*ease(((proto-a) @ LUMA-5)/26)
    return a+w[...,None]*(proto-a), w>0

def d3(a,x,y):
    # Straight central control gives way to one continuous turn, not isolated nudges by row.
    yy=[296,298,300,304,308,314,320,324,329]
    track=[1275,1275,1274,1271,1269,1266,1262,1258,1254]
    delta=[0,0,.8,3.8,4.7,4.8,4.0,2.1,0]
    t=np.clip(y,yy[0],yy[-1])
    center=PchipInterpolator(yy,track)(t)
    shift=PchipInterpolator(yy,delta)(t)
    weight=ease((x-center+13.0)/13.)*ease((center+14.-x)/10.)
    dx=shift*weight
    z=warp(a,y,x-dx)
    z[dx==0]=a[dx==0]
    return z,dx>0

def graphic(seq, names, box, scale, columns, path):
    l,t,r,b=box; w,h=(r-l)*scale,(b-t)*scale
    p=Image.new('RGB',(columns*(w+8),((len(seq)+columns-1)//columns)*(h+28)),'#f3efe6')
    d=ImageDraw.Draw(p); f=ImageFont.truetype('DejaVuSans.ttf',14)
    for i,(im,name) in enumerate(zip(seq,names)):
        xx,yy=i%columns*(w+8),i//columns*(h+28)
        d.text((xx+4,yy+3),name,font=f,fill='#222222')
        p.paste(im.crop((l,t,r,b)).resize((w,h),Image.Resampling.BICUBIC),(xx+4,yy+24))
    p.save(path,quality=89)

def main(original, study, destination):
    out=Path(destination);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(study).convert('RGB');assert b.size==(434,259)
    a=np.asarray(b,dtype=float);yy,xx=np.indices(a.shape[:2],dtype=float);x,y=xx+OX,yy+OY
    raw=np.asarray(Image.open(original).convert('RGB'))
    m=(237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy)
    o=np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1)
    b1v,m1=b1(a,x,y);d3v,m3=d3(a,x,y)
    assert not np.any(m1&m3)
    z=np.rint(np.clip(b1v+d3v-a,0,255)).astype('uint8')
    changed=np.any(z!=a,axis=-1)
    assert not np.any(changed & ~(m1|m3))
    assert np.any(changed&m1) and np.any(changed&m3)
    # Adjacent central control, D5 and heel exterior are not changed.
    for keep in ((y<=298)&(x>1240), (x>=1286)&(y>=296)):
        assert not np.any(changed&keep)
    Z,O=Image.fromarray(z),Image.fromarray(o)
    red=np.rint(a*.45+142).clip(0,255).astype('uint8')
    red[changed]=[226,30,51]
    seq=[O,b,Z,Image.fromarray(red),Image.blend(O,b,.5),Image.blend(O,Z,.5)]
    names=['Original','987','988','Red vs 987','Original / 987 (50%)','Original / 988 (50%)']
    for k,box,s,n in [('PIE',(0,0,434,259),1,3),('B1',(209,105,269,154),4,3),('D3',(365,112,433,158),4,3)]:
        graphic(seq,names,box,s,n,out/f'PIE_PERFILES_988_{k}.jpg')
    Z.save(out/'PIE_PERFILES_988_ESTUDIO.png')
    with (out/'medida_988.csv').open('w',newline='') as fp:
        w=csv.writer(fp); w.writerow(['id','check','station','Original','987','988'])
        for v in range(296,323,2):
            ctr=1276-.60*max(v-302,0)
            q=np.arange(1253,1284)
            valid=(q>ctr-9)&(q<ctr+5)
            def pos(im):
                band=(im[v-OY-1:v-OY+2,q-OX]@LUMA).mean(0)
                g=gaussian_filter1d(band,1.25,order=1)
                return int(q[valid][np.argmin(g[valid])])
            w.writerow(['D3','inner dark transition x (px)',v,*[pos(vv) for vv in (o,a,z)]])
        for P in [(1111,312),(1114,312),(1117,312),(1114,306),(1114,318)]:
            x0,y0=P
            w.writerow(['B1','luminance',f'{x0}/{y0}',*[round(im[y0-OY,x0-OX]@LUMA,1) for im in (o,a,z)]])
    print('Changed pixels B1/D3:',np.count_nonzero(m1&changed),np.count_nonzero(m3&changed))

if __name__=='__main__':
    main(*sys.argv[1:])
