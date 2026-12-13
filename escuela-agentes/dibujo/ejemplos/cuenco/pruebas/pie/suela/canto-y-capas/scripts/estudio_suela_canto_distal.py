"""One-variable-at-a-time sole studies. Original is comparison only."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Independently registered view')[0])
p=Image.open('PIE_CORREA_A2_EMPALME_CAPA.png').convert('RGBA')
study=base.copy(); study.paste(p,(922,281),p)
B=np.array(study)
a1,a2=complex(920,399),complex(1010,409)
b1,b2=complex(920,398),complex(1010,404)
z=(a2-a1)/(b2-b1);off=a1-z*b1
r2=aligned.transform(study.size,Image.Transform.AFFINE,(z.real,-z.imag,off.real,z.imag,z.real,off.imag),resample=Image.Resampling.BICUBIC)
def path(xs,ys):
    return PchipInterpolator(xs,ys)(np.clip(X,xs[0],xs[-1]))
def span(lo,hi,soft):return smooth((X-lo)/soft)*smooth((hi-X)/soft)
def slab(lo,hi):return smooth((Y-lo)/1.4)*smooth((hi-Y)/1.6)
xs=[899,919,938,960,980,1001,1020,1040,1056]
stitch=path(xs,[392,398,402,405,406,405,402,399,395])
floor=path(xs,[410,419,424,427,428,427,424,418,414])
seam=path(xs,[386,387,387,390,392,389,391,388,385])
rng=np.random.default_rng(321)
# Directional material follows the sole's curve, not a row of parallel vector lines.
coarse=gaussian_filter(rng.normal(size=A.shape[:2]),(.48,2.1))
coarse=np.clip(coarse/coarse.std(),-2.6,2.6)
xy=np.array([Y-stitch+400,X])
from scipy.ndimage import map_coordinates
long=map_coordinates(coarse,xy,order=1,mode='nearest')
face=slab(stitch+1.6,floor-1.6)*span(899,1056,13)
contact=slab(seam-.5,stitch-3.5)*span(917,1044,11)
press=np.exp(-.5*((Y-seam-1.4)/2.05)**2)
breaks=np.clip(.76+.18*np.sin(X*.13)+.13*long,.22,1)
heel=(np.exp(-.5*((Y-stitch-7.5)/2)**2)-.76*np.exp(-.5*((Y-stitch-3)/1.35)**2))
measures=[
 (321,'Apoyo bajo los dedos',-22*contact*press*breaks),
 (322,'Veta del canto',face*long*6),
 (323,'Canto hacia la base',face*heel*13),
 (324,'Giro irregular sin ribete',face*(heel*(6+4*breaks)+4.2*long)),
]
out=[('Original: encaje de la suela',r2),('Control: estudio 312',study)]
for n,name,v in measures:
    result=np.uint8(np.clip(np.rint(B+v[...,None]),0,255))
    y,x=np.nonzero(np.any(result!=B,axis=-1))
    print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    assert 899<=x.min()<=x.max()<=1056 and 385<=y.min()<=y.max()<=428
    out.append((f'{n} · {name}',Image.fromarray(result)))
w=275; im=Image.new('RGB',(3*w,844),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%3*w+8,i//3*422+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate((m,Image.blend(r2,m,.5))):
        im.paste(q.crop((890,382,1070,431)).resize((258,85),Image.Resampling.LANCZOS),(x,y+20+j*86))
    im.paste(m.crop((873,275,1134,431)).resize((218,117),Image.Resampling.LANCZOS),(x+18,y+192))
    q=(r if i==0 else m).copy();q.thumbnail((208,101),Image.Resampling.LANCZOS);im.paste(q,(x+25,y+311))
im.save('PIE_SUELA_CANTO_DISTAL_COTEJO.jpg',quality=78,optimize=True)
