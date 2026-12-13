"""Repaint lower F2 volume with toes, nails and contact boundaries locked."""
from pathlib import Path
src=Path('estudio_f2_f3_asientos.py')
exec(src.read_text().split('for n,label,dx,sharp,long')[0])
# Hand-read sections inside F2: below nail / inside lower toe edge.
xxs=[916,921,927,933,939,945,950]
top=np.interp(X,xxs,[371,374,376,377,375,373,370])
bottom=np.interp(X,xxs,[374,379,382,383,383,381,377])
zone=(X>=916)&(X<950)&(Y>top)&(Y<bottom)
s=(Y-top)/np.maximum(1,bottom-top)
side=ramp((X-916)/5)*ramp((950-X)/7)
for n,label,ctr,spread,power,twist in [
    (442,'Giro corto hacia la base',.72,.24,19,0),
    (443,'El flanco gira hacia el costado',.54,.32,24,.24),
    (444,'Dos valores enlazados sin ribete',.60,.36,28,.32),
]:
    peak=ctr+twist*np.sin((X-928)/11)
    inward=np.exp(-.5*((s-peak)/spread)**2)
    if n==444:
        inward=.73*inward+.27*np.exp(-.5*((s-.23)/.33)**2)*ramp((X-923)/17)
    mask=zone*side*ramp(s/.24)*ramp((1-s)/.135)
    shade=(power+1.5*np.clip(grain,-2,2))*inward*mask
    F=np.uint8(np.clip(np.rint(Q.astype(float)-shade[...,None]),0,255))
    assert np.array_equal(Q[~zone],F[~zone])
    yy,xx=np.where(np.any(F!=Q,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()),float(shade.max()))
    rows.append((f'{n} · {label}',Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(rows):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(local,m,.5)]):
        panel.paste(q.crop((909,348,962,397)).resize((139,125)),(x+86,y+22+j*126))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((222,132)),(x+5,y+275))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_F2_GIRO_SOMBRA_PROPIA_COTEJO.jpg',quality=82,optimize=True)
