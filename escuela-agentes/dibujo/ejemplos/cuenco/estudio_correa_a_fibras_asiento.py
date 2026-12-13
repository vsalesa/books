"""Loose fibre relief on the near end of A; not a new stitch or outline."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
exec(src.read_text().split(chr(10)+'panel=')[0])
baseline=np.array(panels[3][1])
right=oldright+.88*add
u=(X-left)/np.maximum(1,right-left)
h=stitch-Y
zone=(Y>=347)&(h>2.2)&(u>.09)&(u<.93)
fade=smooth((Y-347)/17)*smooth((h-2.2)/2.3)*smooth((u-.09)/.12)*smooth((.93-u)/.12)*zone
# Each knot has a light-facing ridge and tiny offset shadow of its own.
rng=np.random.default_rng(1168)
relief=np.zeros_like(Y,dtype=float)
high=np.zeros_like(relief)
for xc,yc,N in [(1073,357,16),(1080,366,24),(1076,377,33),(1064,386,15),(1094,379,11)]:
    for _ in range(N):
        x0=xc+rng.normal(0,4)
        y0=yc+rng.normal(0,5)
        slope=rng.uniform(-.22,.58)
        leng=rng.uniform(1,3.8)
        wid=rng.uniform(.25,.72)
        amp=rng.uniform(.52,1.3)
        dx=X-x0
        dy=Y-y0
        d0=(dx-slope*dy)/wid
        d1=(dx-.64-slope*(dy-.36))/wid
        t=np.exp(-.5*((dy/leng)**2))
        high+=amp*t*np.exp(-.5*d0*d0)
        relief+=amp*t*np.exp(-.5*d1*d1)
comp=[('Referencia anclada',near_ref),('452 · control',Image.fromarray(baseline))]
for n,label,hi0,lo0 in [
    (457,'Fibra tenue en grupos',5,4),
    (458,'Fibras partidas con microsombra',10,7),
    (459,'Desgaste marcado junto al asiento',17,12)
]:
    shift=fade*(hi0*np.minimum(high,2)-lo0*np.minimum(relief,2))
    F=np.uint8(np.clip(np.rint(baseline.astype(float)+shift[...,None]),0,255))
    assert np.array_equal(F[~zone],baseline[~zone])
    assert np.array_equal(F[Y>=stitch],baseline[Y>=stitch])
    yy,xx=np.where(np.any(F!=baseline,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()),round(float(shift.max()),2))
    comp.append((str(n)+' · '+label,Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(comp):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near_ref,m,.5)]):
        panel.paste(q.crop((1024,319,1130,410)).resize((151,130)),(x+85,y+22+j*132))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((210,125)),(x+13,y+291))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_CORREA_A_FIBRAS_ASIENTO_COTEJO.jpg',quality=84,optimize=True)
