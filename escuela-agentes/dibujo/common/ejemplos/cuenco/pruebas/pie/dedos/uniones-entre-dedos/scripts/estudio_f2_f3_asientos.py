"""Model two short contact shadows: not another continuous front band."""
from pathlib import Path
src=Path('estudio_suela_rebote_plantilla.py')
exec(src.read_text().split('for n,label,v,contact,patchy')[0])
# Shift only the registered reference for side-by-side/overlay inspection.
p0,p1=complex(930,369),complex(962,374)
q0,q1=complex(928,371),complex(960,377)
m=(q1-q0)/(p1-p0); off=q0-m*p0
local=aligned.transform(base.size,Image.Transform.AFFINE,
    (m.real,-m.imag,off.real,m.imag,m.real,off.imag),
    resample=Image.Resampling.BICUBIC)
dy=Y-lo
zone=span&(X>=915)&(X<982)&(dy<11)
ease=ramp((X-915)/6)*ramp((982-X)/7)*ramp(dy/1.1)*ramp((11-dy)/2)*zone
rows=[('Referencia anclada',local),('Estudio · control',base)]
for n,label,dx,sharp,long in [
    (439,'Dos apoyos separados',0,14,1.9),
    (440,'Dos apoyos al lado de cada giro',3,19,1.8),
    (441,'Contacto corto y sombra en relevo',3,18,3.8)
]:
    f2=np.exp(-.5*((X-931-dx)/8)**2-.5*((dy-1.6)/1.2)**2)
    f3=np.exp(-.5*((X-959-dx)/9)**2-.5*((dy-1.4)/1.1)**2)
    broad=np.exp(-.5*((dy-6.2)/2.3)**2)*(g(926,389,12,8,.27)+g(963,397,14,8,.21))
    # Lift the old veil only behind the new contact; do not paint another stripe.
    shift=ease*(5*broad-(sharp+.7*grain)*np.maximum(f2,f3)-
       (0 if long<2 else 4)*np.exp(-.5*((dy-3.1)/long)**2)*np.maximum(f2,f3)**.5)
    F=np.uint8(np.clip(np.rint(Q.astype(float)+shift[...,None]),0,255))
    assert np.array_equal(F[~zone],Q[~zone])
    yy,xx=np.where(np.any(F!=Q,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    rows.append((f'{n} · {label}',Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(rows):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(local,m,.5)]):
        panel.paste(q.crop((907,354,987,412)).resize((222,122)),(x+47,y+22+j*124))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((222,132)),(x+5,y+271))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_F2_F3_ASIENTOS_COTEJO.jpg',quality=82,optimize=True)
