"""P-04: toe contour and the receiving footbed are separate study layers."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates

ORIGIN = (876, 175)
CROP = (80, 153, 196, 231)
OLD = [(970,385),(977,390),(988,390),(995,388),(1002,386),
       (1009,390),(1018,392),(1027,392),(1034,390),(1041,385),(1047,381),(1051,380)]
NEW = [(970,385),(977,390),(988,393),(998,391),(1005,386),
       (1011,390),(1020,393),(1027,393),(1035,391),(1041,387),(1047,383),(1051,381)]
WINDOWS = {'F1 pad':(1023,389),'F1 footbed':(1024,396),'F2 pad':(987,389),
           'F2 footbed':(989,396),'gap':(1005,386)}

def ease(t):
    t = np.clip(t,0,1)
    return t*t*(3-2*t)

def gauss(t):
    return np.exp(-t*t)

def rail(points, x):
    u,v = np.asarray(points).T
    return PchipInterpolator(u,v)(np.clip(x,u[0],u[-1]))

def sample(a,x,y):
    return np.stack([map_coordinates(a[...,k],[y,x],order=1,mode='nearest') for k in range(3)],-1)

def rgb(a):
    return np.uint8(np.clip(a+.5,0,255))

def render(base, x, y, profile, gap, rim, contacts):
    """No reference samples. Don't resample the receiving plane as part of the toe warp."""
    old, target = rail(OLD,x), rail(profile,x)
    contour_scope = ease((x-968)/7)*ease((1050-x)/5)*ease((y-369)/9)
    target = old+(target-old)*contour_scope
    inside = target-y
    dx = gap*gauss((x-1004)/11)*ease((y-363)/22)
    sx = x-contour_scope*dx
    src_border = rail(OLD,sx)
    # Keep destination skin on the skin side even when the separating edge moves sideways.
    sy = y+np.minimum(inside,11)/11*(target-src_border)-(target-src_border)
    sy = np.minimum(sy,src_border-1.6)
    skin = sample(base,sx-ORIGIN[0],sy-ORIGIN[1])
    lip = ease((3.1-inside)/2.8)*ease((inside+0.9)/1.4)*contour_scope
    skin -= (rim*lip)[...,None]
    skin_mask = ease((inside+.65)/1.55)
    local_skin = contour_scope*ease((13-inside)/7)
    out = base*(1-(skin_mask*local_skin)[...,None])+skin*(skin_mask*local_skin)[...,None]
    # Rebuild only the newly revealed surface, using values from adjacent footbed.
    band = y-target
    exposed = contour_scope*ease((band+.5)/1.5)*ease((old+1.5-y)/2.6)
    receiving = sample(base, x-ORIGIN[0], np.maximum(y,old+4.0)-ORIGIN[1])
    out = out*(1-exposed[...,None])+receiving*exposed[...,None]
    f1,f2,notch,turn = contacts
    contact = ease((band+.6)/1.2)*(f1*gauss((x-1025)/14)*gauss((band-1.4)/2.1)
              +f2*gauss((x-987)/13)*gauss((band-1.8)/2.5))
    # Gap and the return under A are explicitly separate from the two support masses.
    cleft = notch*gauss((x-(1005.5+np.maximum(386-y,0)*.33))/3.0)*gauss((y-386)/7.0)
    under_a = turn*gauss((x-1044)/4.3)*gauss((y-386.6)/4.4)*ease((band+1.6)/2.1)
    out -= ((contact+cleft+under_a)*contour_scope)[...,None]
    protected = (x<=968)|(x>=1050)|(y<=369)|(y>=402)
    out[protected] = base[protected]
    out = rgb(out)
    assert np.array_equal(out[protected],rgb(base)[protected])
    return out

def panel(pics, labels, box, scale, ncols):
    w,h=(box[2]-box[0])*scale,(box[3]-box[1])*scale
    out=Image.new('RGB',(ncols*w,((len(pics)+ncols-1)//ncols)*(h+21)),'#f8f2eb')
    for i,(pic,label) in enumerate(zip(pics,labels)):
        x,y=(i%ncols)*w,(i//ncols)*(h+21)
        ImageDraw.Draw(out).text((x+7,y+5),label,fill='#38291f')
        out.paste(pic.crop(box).resize((w,h),Image.Resampling.LANCZOS),(x,y+21))
    return out

def main():
    b,p,ref,out=map(Path,sys.argv[1:5]);out.mkdir(parents=True,exist_ok=True)
    im,prior=[Image.open(q).convert('RGB') for q in (b,p)]
    a=np.asarray(im,float)
    y,x=np.indices(a.shape[:2],dtype=float);X,Y=x+ORIGIN[0],y+ORIGIN[1]
    near=[(xx, yy+(.65 if 1017<=xx<=1041 else 0)) for xx,yy in NEW]
    specs=[
        (NEW,2.4,0,(0,0,0,0)),
        (NEW,2.4,17,(0,0,0,0)),
        (NEW,2.4,17,(7,5,21,0)),
        (near,2.4,21,(11,8,31,16)),
        (NEW,2.4,19,(10,8,28,21))]
    arr=[render(a,X,Y,*s) for s in specs]
    pics=[Image.fromarray(z) for z in arr]
    raw=np.asarray(Image.open(ref).convert('RGB'))
    source=Image.fromarray(np.uint8(sample(raw,1222.65518+1.3210791*x-.03008875*y,
                                           237.47354+1.32193154*y+.03077790*x)))
    z=arr[-1]; iz=pics[-1]; key='PIE_F1_F2_PLANOS_SEPARADOS'
    sc=CROP; foot=(0,0,im.width,im.height)
    iz.save(out/f'{key}_ESTUDIO.png')
    d=np.max(abs(z.astype(float)-np.asarray(prior,float)),axis=-1);red=z.copy(); m=d>=6
    red[m]=rgb(red[m]*.30+np.array([251,32,28])*.70)
    panel([source,prior,iz,Image.fromarray(red)],['Original','963','968','Red vs 963'],sc,4,2).save(out/f'{key}_MICRORRECORTES.png')
    for box,scale,sfx in [(sc,3,'SUPERPOSICION'),(foot,1,'COTEJO')]:
        panel([source,prior,iz,Image.blend(source,prior,.5),Image.blend(source,iz,.5)],['Original','963','968','Original / 963 (50%)','Original / 968 (50%)'],box,scale,3).save(out/f'{key}_{sfx}.jpg',quality=94)
        panel([source,im,prior]+pics,['Original','958','963','964','965','966','967','968'],box,scale,3).save(out/f'{key}_SERIE_{sfx}.jpg',quality=94)
    for name,(xx,yy) in WINDOWS.items():
        sel=(abs(X-xx)<=2)&(abs(Y-yy)<=2)
        print(name,[round(float(np.median(v[sel]@np.array([.213,.715,.072]))),1) for v in (a,np.asarray(source),np.asarray(prior),*arr)])
    print('diff vs 963',int((d>0).sum()),int(m.sum()))
    print('diff vs 958',int(np.any(z!=a,axis=-1).sum()))

if __name__=='__main__':
    main()
