"""Isolate A's turning edge as a tonal plane, on the 424 silhouette."""
from pathlib import Path
src=Path('estudio_correa_a_plano_opaco.py')
exec(src.read_text().split('panel=')[0])
baseline=np.array(rows[2][1])
kx=[922,930,942,954,969,983,996,1009,1020,1028,1036,1044,1052,1061]
bottom=c(kx,[337,333,321,314,307,302,299,300,306,316,332,350,374,392],X)
width=c(kx,[0.3,1.9,3.8,5.5,6.1,6.7,7.3,7.1,6.3,5.9,5.1,4,3.5,3],X)
dd=(bottom-Y)/np.sqrt(1+gaussian_filter(np.gradient(bottom,axis=1),(0,1.2))**2)
# Hand-read direction from the original; preserve painted pixels at the silhouette.
span=(X>=922)&(X<1061)&(dd>=1)&(dd<13)
along=smooth((X-922)/12)*smooth((1061-X)/22)*span
dry=grain*.65
panels=[('Referencia anclada',far_ref),('424 · control',Image.fromarray(baseline))]
for n,label,thick,power,gradation,bounce in [
    (433,'Canto corto, oscuro y fino',.70,24,1.7,0),
    (434,'Canto ancho, transición suave',1.16,22,3.1,0),
    (435,'Canto con rebote interrumpido',.92,26,2.1,6),
]:
    a=along*smooth((dd-1)/.9)*smooth((thick*width-dd)/gradation)
    brighten=bounce*along*g(970,304,25,11,-.23)*np.exp(-.5*((dd-thick*width-1.6)/1.9)**2)
    shift=-(power+dry)*a+brighten
    F=np.uint8(np.clip(np.rint(baseline.astype(float)+shift[...,None]),0,255))
    assert np.array_equal(F[~span],baseline[~span])
    yy,xx=np.where(np.any(F!=baseline,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()),float(shift.min()))
    panels.append((str(n)+' · '+label,Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(panels):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(far_ref,m,.5)]):
        panel.paste(q.crop((919,260,1064,354)).resize((207,125)),(x+54,y+22+j*127))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((213,127)),(x+10,y+281))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_CORREA_A_CANTO_CONTINUO_COTEJO.jpg',quality=82,optimize=True)
