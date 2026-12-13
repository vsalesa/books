"""Repaint the insole plane before adding a contact shadow."""
from pathlib import Path
src=Path('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Sketch exposed edges')[0])
from scipy.ndimage import map_coordinates
study=base.copy()
for f,at in [('PIE_CORREA_A2_EMPALME_CAPA.png',(922,281)),
             ('PIE_CORREA_C_RAIZ_CAPA.png',(1095,188))]:
    p=Image.open(f).convert('RGBA');study.paste(p,at,p)
Q=np.array(study); A=Q.astype(float)
# Match nail centres with a similarity, then read the under-toe contact.
p0,p1=complex(985,379),complex(1016,375)
q0,q1=complex(985,375),complex(1016,377)
m=(q1-q0)/(p1-p0); off=q0-m*p0
near=aligned.transform(study.size,Image.Transform.AFFINE,
    (m.real,-m.imag,off.real,m.imag,m.real,off.imag),
    resample=Image.Resampling.BICUBIC)
toe=PchipInterpolator([981,990,1001,1007,1013,1024,1034,1041],
                      [390,392,389.5,387.8,389.6,391,388.2,386])(np.clip(X,981,1041))
dy=Y-toe
zone=(X>=981)&(X<=1041)&(dy>=.45)&(Y<=399)
blend=smooth((dy-.45)/2.3)*smooth((399.5-Y)/3)*smooth((X-981)/8)*smooth((1041-X)/7)*zone
# Estimate the material's broad value from exposed study insole; no
# original pixels or masks of the nails enter the painted pixels.
source=np.stack([map_coordinates(A[...,j],[np.clip(toe+8.8+.30*dy,396,406),X-4],order=1,mode='nearest') for j in range(3)],axis=-1)
cores=np.exp(-.5*((X-1008)/4.3)**2-.5*((dy-2.7)/1.8)**2)
rng=np.random.default_rng(4135)
grain=gaussian_filter(rng.normal(size=zone.shape),(.41,.70));grain/=grain.std()
rows=[('Referencia anclada',near),('247 · giro conservado',study)]
for n,label,k,cut,dry in [
    (415,'Retirar la banda continua',.74,0,0),
    (416,'Suelo y contacto puntual',.74,24,0),
    (417,'Apoyo con grano discontinuo',.72,22,4)]:
    contact=zone*cores*cut*smooth((dy-.45)/1.4)
    patch=source+3
    F0=A*(1-(k*blend)[...,None])+patch*(k*blend)[...,None]
    F0+=(dry*np.clip(grain,-1.7,1.7)*blend-contact)[...,None]
    F=np.uint8(np.clip(np.rint(F0),0,255))
    assert np.array_equal(Q[~zone],F[~zone])
    yy,xx=np.where(np.any(F!=Q,axis=-1));print(n,len(xx),tuple(map(int,[xx.min(),yy.min(),xx.max(),yy.max()])))
    rows.append((f'{n} · {label}',Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(rows):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near,m,.5)]):
        panel.paste(q.crop((972,351,1045,405)).resize((204,110)),(x+57,y+22+j*111))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((248,148)),(x+25,y+253))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+224,y+386))
panel.save('PIE_F4_F5_SEPARAR_BANDA_COTEJO.jpg',quality=82,optimize=True)
