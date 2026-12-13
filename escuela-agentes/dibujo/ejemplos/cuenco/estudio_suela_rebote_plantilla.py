"""Differentiate the exposed insole from the toe contact, not the stitching."""
from pathlib import Path
src=Path('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Sketch exposed edges')[0])
from scipy.ndimage import gaussian_filter
for name,xy in [('PIE_CORREA_A2_EMPALME_CAPA.png',(922,281)),('PIE_CORREA_C_RAIZ_CAPA.png',(1095,188))]:
    im=Image.open(name).convert('RGBA');base.paste(im,xy,im)
Q=np.array(base)
xk=[885,897,911,927,946,966,985,1003,1023,1039,1057]
lo=np.interp(X,xk,[369,374,380,385,390,394,397,394,394,393,388])
hi=np.interp(X,xk,[380,390,397,403,407,409,409,407,405,401,395])
def ramp(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
a=(Y-lo)/np.maximum(1,hi-lo)
span=(X>=885)&(X<1057)&(Y>lo)&(Y<hi)
end=ramp((X-885)/14)*ramp((1057-X)/18)*span
rng=np.random.default_rng(42)
grain=gaussian_filter(rng.normal(size=span.shape),(.35,.68))
grain/=grain.std()
rows=[('Referencia anclada',aligned),('Estudio · control',base)]
for n,label,v,contact,patchy in [
    (436,'Plano claro separado del contacto',18,7,0),
    (437,'Plano claro con desgaste desigual',23,9,.44),
    (438,'Rebote concentrado entre apoyos',24,10,.68)
]:
    middle=ramp((a-.08)/.37)*ramp((.99-a)/.33)
    variation=1-patchy+patchy*(g(938,397,19,7,.14)+.82*g(997,402,26,6,-.05))
    footshadow=contact*np.exp(-.5*((a-.17)/.105)**2)*ramp(a/.09)
    tint=end*((v+1.4*grain)*variation*middle-footshadow*ramp((1-a)/.40))
    F=np.uint8(np.clip(np.rint(Q.astype(float)+tint[...,None]),0,255))
    assert np.array_equal(F[~span],Q[~span])
    yy,xx=np.where(np.any(F!=Q,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    rows.append((f'{n} · {label}',Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(rows):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(aligned,m,.5)]):
        panel.paste(q.crop((878,347,1063,429)).resize((275,122)),(x+19,y+22+j*124))
    panel.paste(m.crop((876,175,1310,434)).resize((222,132)),(x+5,y+271))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_SUELA_REBOTE_PLANTILLA_COTEJO.jpg',quality=82,optimize=True)
