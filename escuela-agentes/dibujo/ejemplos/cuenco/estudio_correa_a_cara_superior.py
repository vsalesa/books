"""Reconstruct the missing upper face of A as part of one leather strap."""
from pathlib import Path
src=Path('estudio_correa_a_ambos_lados.py')
exec(src.read_text().split('def ramp')[0])
Q=joined
xs=[949,966,980,997,1013,1027,1040,1054,1067,1080,1094,1108]
old=c(xs,[301.5,292,286.5,283,282.7,281.6,281,281,293,311,327,345],X)
rim=c(xs,[301.5,291,281,268,255,247,241,243,250,265,281,304],X)
join=c(xs,[309.6,306.2,303.5,302.7,301.4,303.4,306.2,314,331,350,367,377],X)
span=(X>=949)&(X<1109)&(Y>=236)&(Y<375)
fade=smooth((X-949)/17)*smooth((1109-X)/24)
rng=np.random.default_rng(42)
grain=gaussian_filter(rng.normal(size=span.shape),(.58,.83));grain/=grain.std()
rows=[('Referencia anclada',far_ref),('406 · control',Image.fromarray(Q))]
for n,label,amount in [(421,'Cara alta · prueba contenida',.34),
                       (422,'Cara alta · escala intermedia',.62),
                       (423,'Cara alta · tramo amplio',.90)]:
    crest=old+amount*(rim-old)
    t=np.clip((Y-crest)/np.maximum(1,join-crest),0,1)
    sy=old+t*(join-old)
    sx=X+4*(1-t)*g(1038,272,18,80,0)
    color=np.stack([map_coordinates(Q[...,j].astype(float),[sy,sx],order=1,mode='nearest') for j in range(3)],axis=-1)
    # Keep one face: new tones blend into the existing rim near the lower turn.
    width=np.maximum(3,old-crest)
    patch=smooth((Y-crest+.25)/1.9)*smooth((join-Y)/6.7)*fade*span
    fill=.64+.36*smooth((old+1-Y)/width)
    color+=(4.2*grain*(1-t)+3.6*np.sin((X+Y*.64)/5.7)*(1-t)-7*g(1022,272,21,24,0)*(1-t))[...,None]
    F=np.uint8(np.clip(np.rint(Q*(1-(patch*fill)[...,None])+color*(patch*fill)[...,None]),0,255))
    assert np.array_equal(Q[~span],F[~span])
    yy,xx=np.where(np.any(F!=Q,axis=-1));print(n,len(xx),tuple(map(int,[xx.min(),yy.min(),xx.max(),yy.max()])))
    rows.append((f'{n} · {label}',Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(rows):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(far_ref,m,.5)]):
        panel.paste(q.crop((943,231,1113,346)).resize((223,109)),(x+45,y+22+j*111))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((248,148)),(x+25,y+253))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+224,y+386))
panel.save('PIE_CORREA_A_CARA_SUPERIOR_COTEJO.jpg',quality=82,optimize=True)
