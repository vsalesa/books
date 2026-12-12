"""Rebuild one short seam segment to test the causes of the artificial comb."""
from pathlib import Path
src=Path(__file__).with_name('estudio_suela_canto_distal.py')
exec(src.read_text().split('measures=')[0])

ridge=path([972,977,982,988,994,999,1005],[405.6,406.3,404.8,405.8,406,405.7,405.5])
mask=span(971,1006,5)*slab(ridge-7.5,ridge+6.6)
rim=np.exp(-.5*((Y-ridge+.8)/.92)**2)
shade=np.exp(-.5*((Y-ridge-1.6)/1.13)**2)
# Rebuild from unstitched study leather immediately above and below the band.
sample=lambda yy:np.stack([map_coordinates(B[...,ch].astype(float),[yy,X],order=1,mode='nearest') for ch in range(3)],axis=-1)
t=smooth((Y-(ridge-3.5))/7)[...,None]
rebuild=(1-t)*sample(ridge-6.7)+t*sample(ridge+6.3)
rebuild+=((14*rim-10*shade+2.55*long)*np.clip(.65+.2*np.sin(X*.38)+.12*long,.22,.93))[...,None]
# Draw three non-identical dark exit holes and a two-sided raised thread.
holes=-20*g(979.2,403.7,1.3,.76,-.22)-15*g(984.2,406.4,1.15,.88,.13)-11*g(999,404.4,1.4,.63,-.16)
thread=21*g(981.6,404.4,.70,2.38,-.16)+13*g(983.2,405.2,.72,1.8,.26)-12*g(984.6,405.8,.63,1.4,.16)
edge=-16*g(996.7,405.1,2.3,.72,-.26)+8*g(997.7,404.2,1.7,.7,-.22)
tests=[
 (330,'Tramo reconstruido, sin hilo',0),
 (331,'Una lazada y tres huecos',holes+thread),
 (332,'Lazada baja y borde mordido',holes+.59*thread+edge),
]
out=[('Original: encaje de la suela',r2),('Control: estudio 312',study)]
for n,label,d in tests:
    d=d[...,None] if n!=330 else 0
    v=B*(1-mask[...,None])+(rebuild+d)*mask[...,None]
    arr=np.uint8(np.clip(np.rint(v),0,255))
    y,x=np.nonzero(np.any(arr!=B,axis=-1));print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    assert 971<=x.min()<=x.max()<=1006 and 397<=y.min()<=y.max()<=414
    out.append((f'{n} · {label}',Image.fromarray(arr)))
w=262; im=Image.new('RGB',(5*w,555),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x=i*w+8
    d.text((x,4),label,font=f,fill='#38291f')
    for j,q in enumerate((m,Image.blend(r2,m,.5))):
        im.paste(q.crop((956,391,1020,422)).resize((245,118),Image.Resampling.LANCZOS),(x,25+j*119))
    im.paste(m.crop((873,275,1134,431)).resize((218,117),Image.Resampling.LANCZOS),(x+14,266))
    q=(r if i==0 else m).copy();q.thumbnail((208,101),Image.Resampling.LANCZOS);im.paste(q,(x+18,395))
im.save('PIE_SUELA_RECONSTRUCCION_SEGMENTO_COTEJO.jpg',quality=78,optimize=True)
