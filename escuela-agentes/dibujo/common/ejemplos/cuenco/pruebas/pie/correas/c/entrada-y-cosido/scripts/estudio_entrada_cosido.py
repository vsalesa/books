"""Repaint only the visible joint of C: the reference supplies diagnostic panels, not paint."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates, gaussian_filter

base, source, out = map(Path, sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
im = Image.open(base).convert('RGB')
a = np.asarray(im, float)
y,x = np.indices(a.shape[:2], dtype=float)
X,Y = x+876,y+175

def smooth(z):
    v=np.clip(z,0,1)
    return v*v*(3-2*v)

def curve(points):
    u,v=np.asarray(points).T
    return PchipInterpolator(u,v)(np.clip(X,u[0],u[-1]))

def g(cx,cy,sx,sy,slope=0):
    return np.exp(-.5*((X-cx)/sx)**2-.5*((Y-cy-slope*(X-cx))/sy)**2)

def line(points, sigma):
    xx,yy=points[0]
    dist=np.full(X.shape,np.inf)
    for (x1,y1) in points[1:]:
        dx,dy=x1-xx,y1-yy
        q=np.clip(((X-xx)*dx+(Y-yy)*dy)/(dx*dx+dy*dy),0,1)
        dist=np.minimum(dist,(X-xx-q*dx)**2+(Y-yy-q*dy)**2)
        xx,yy=x1,y1
    return np.exp(-dist/(2*sigma*sigma))

top=curve([(1206,206),(1215,211),(1222,215),(1231,216),(1237,217),(1241,219)])
low=curve([(1206,229),(1215,233),(1222,235),(1230,237),(1236,237),(1241,235)])
q=(Y-top)/np.maximum(low-top,1)
mask_face=smooth((X-1206)/10)*smooth((Y-top-.1)/2.6)*smooth((low-Y)/2.2)*smooth((1242-X)/4)
locked=(X<=1206)|(X>=1251)|(Y<=210)|(Y>=249)
rng=np.random.default_rng(954)
noise=rng.normal(size=X.shape)
fib=gaussian_filter(noise,(.48,1.35))*13+noise*1.25
contact=g(1233.5,238.7,4.0,4.4,-.23)*smooth((Y-low+.4)/2.3)*smooth((1240-X)/3.3)
shade=np.array([5.0,1.7,-5.7])
lum=a@np.array([.213,.715,.072])

def paint(p):
    depth, seat, wear, stitch, knot, vertical = p
    surface=(128 - depth*(19*g(1227,223,13,7)+42*g(1235,222,4.7,5.9,-.08))
        +8*g(1219,220,10,3.8,.34)-14*smooth((q-.72)/.28)+fib*wear)
    # Uneven wear; follows the diagonal body and stops before the occluder.
    for path, amplitude, sigma in [
        ([(1211,216),(1216,218),(1220,220),(1223,222)],10,.66),
        ([(1216,222),(1220,224),(1224,226),(1226,228)],8,.60),
        ([(1224,217),(1228,219),(1231,221)],-11,.48),
        ([(1227,229),(1230,231),(1231,233)],8,.50)]:
        surface+=amplitude*wear*line(path,sigma)
    for xx,yy,ll,k in [(1214,228,2.4,.74),(1222,231,3.6,1),(1228,233,2.0,.62)]:
        # Socket shadows and irregular little exposed threads, not a continuous piping line.
        surface+=stitch*k*(-24*g(xx,yy+.7,.60,.66)-19*g(xx+ll,yy+.8,.63,.64)
           +36*line([(xx+.4,yy+.1),(xx+ll*.52,yy-1.0),(xx+ll-.4,yy+.3)],.47))
    rgb=(surface[...,None]+shade)*.78+a*.22
    z=a*(1-mask_face[...,None])+rgb*mask_face[...,None]
    # Attach the projected shadow to the edge of the receiver and place two planar accents
    # on the fold rather than continuing the broad highlight around a simulated tube.
    turn=(13*line([(1236,217),(1239,219),(1241,222),(1242,225)],.81)
          -21*line([(1240,216),(1243,219),(1245,225),(1243,230)],1.32)
          +12*line([(1242,233),(1244,229),(1245,226)],.57)
          +vertical*8*line([(1243,216),(1246,220),(1248,224)],.66))
    z+=(-seat*24*contact+knot*turn)[...,None]
    if vertical>1:
        # Distinct shoulder and outer edge on the visible loop; do not extend its hidden end.
        shoulder=line([(1235,216),(1238,216),(1240,218),(1242,221),(1243,225),(1243,229),(1241,233)],1.26)
        front=line([(1239,215),(1242,216),(1245,219),(1247,223),(1248,226),(1247,229),(1244,234)],1.08)
        gap=line([(1241,219),(1244,223),(1245,227),(1244,231)],.74)
        corner=g(1237.2,223.6,2.1,3.8,-.25)
        yarn=(9*line([(1244,220),(1245,221),(1245,222)],.48)
              +12*line([(1246,227),(1246,228)],.39)
              -11*line([(1244,222),(1245,223)],.54))
        z+=(18*shoulder+21*front-22*gap-16*corner+yarn)[...,None]
    z=np.rint(z).clip(0,255).astype('uint8')
    z[locked]=np.uint8(a[locked])
    assert np.array_equal(z[locked],a[locked])
    return z

# Four joint treatments with differing emphasis: form, receiver, stitches, balanced.
params=[(1.13,.6,.70,.65,.58,.40),(.75,1.25,.84,.83,.88,.25),
        (.88,.94,1.24,1.33,.75,.50),(1.01,1.0,1.04,1.12,1.03,.82),(1.05,1.0,1.06,1.22,.84,1.30)]
vals=[paint(p) for p in params]
raw=np.asarray(Image.open(source).convert('RGB'))
coords=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=np.stack([map_coordinates(raw[...,k],coords,order=1) for k in range(3)],-1)
rr=Image.fromarray(ref)
R=[Image.fromarray(z) for z in vals]
selection=int(sys.argv[4]) if len(sys.argv)>4 else 4
z=vals[selection]; zz=R[selection]; tag=str(954+selection)
diff=np.max(abs(z.astype(float)-a),axis=-1)
red=z.copy(); m=diff>=6; red[m]=(red[m]*.30+np.array([251,32,28])*.70).astype('uint8')
def panel(items,labels,box,scale,ncols):
    w=(box[2]-box[0])*scale;h=(box[3]-box[1])*scale
    o=Image.new('RGB',(ncols*w,((len(items)+ncols-1)//ncols)*(h+21)),'#f8f2eb')
    for i,(pic,title) in enumerate(zip(items,labels)):
        xx=(i%ncols)*w;yy=(i//ncols)*(h+21)
        ImageDraw.Draw(o).text((xx+7,yy+5),title,fill='#38291f')
        o.paste(pic.crop(box).resize((w,h),Image.Resampling.LANCZOS),(xx,yy+21))
    return o
p='PIE_C_ENTRADA_COSIDO'; crop=(310,21,389,80); full=(0,0,434,259)
zz.save(out/f'{p}_ESTUDIO.png')
panel([rr,im,zz,Image.fromarray(red)],['Original','953',tag,'Rojo / diff vs 953'],crop,4,2).save(out/f'{p}_MICRORRECORTES.png')
panel([rr,im,zz,Image.blend(rr,zz,.5)],['Original','953',tag,tag+' / original (50%)'],full,1,2).save(out/f'{p}_COTEJO.jpg',quality=94)
for b,scale,sfx in [(crop,3,'SERIE'),(full,1,'SERIE_PIE')]:
    panel([rr,im]+R,['Original','953','954','955','956','957','958'],b,scale,3).save(out/f'{p}_{sfx}.jpg',quality=93)
norm=[(1152,196,.48),(1166,204,.42),(1180,210,.43),(1194,216,.45),(1208,220,.42),(1222,226,.31),(1228,226,.23)]
t=np.arange(-21,23); strip=Image.new('RGB',(792,7*67),'#f8f2eb')
for i,(xx,yy,sl) in enumerate(norm):
    dx=-sl/np.hypot(sl,1);dy=1/np.hypot(sl,1)
    for j,u in enumerate((ref,a,z)):
        vv=np.stack([map_coordinates(u[...,k].astype(float),[yy+t*dy-175,xx+t*dx-876],order=1) for k in range(3)],-1)
        strip.paste(Image.fromarray(np.uint8(vv)[None]).resize((264,32),Image.Resampling.NEAREST),(264*j,i*67+16))
        draw=ImageDraw.Draw(strip);draw.text((264*j+4,i*67+2),f'{["Original","953",tag][j]} x{xx}',fill='black')
        for t0 in range(-20,22,5): draw.text((264*j+6*(t0+21)-3,i*67+51),str(t0),fill='black')
strip.save(out/f'{p}_NORMALES.png')
for name,xx,yy in [('frente',1222,226),('bajo pliegue',1234,222),('giro',1243,224),('apoyo',1234,240)]:
    sel=(abs(X-xx)<=2)&(abs(Y-yy)<=2)
    print(name,[round(float(np.median(v[sel]@np.array([.213,.715,.072]))),1) for v in (a,ref,z)])
print(tag,'diff',int((diff>0).sum()),int(m.sum()))
