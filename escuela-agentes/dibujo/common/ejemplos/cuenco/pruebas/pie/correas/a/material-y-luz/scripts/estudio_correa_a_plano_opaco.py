"""Repaint A with an opaque upper leather plane and a protected lower seam.

Inputs are those for estudio_correa_a_cara_superior.py. Reference pixels are
used only in the contact sheet; the painting samples solely the study.
"""
from pathlib import Path
src=Path('estudio_correa_a_cara_superior.py')
exec(src.read_text().split('for n,label,amount')[0])
support=(X>=949)&(X<1109)&(Y>=236)&(Y<375)
for n,label,amount,soft in [(424,'Cresta baja sin transparencia',.48,2.1),(425,'Cresta media, cara continua',.65,2.1),(426,'Cresta amplia, borde blando',.76,3.8)]:
    crest=old+amount*(rim-old)*fade
    t=np.clip((Y-crest)/np.maximum(1,join-crest),0,1)
    # Safely sample inside the existing plane, not its former bright edge.
    inset=np.minimum(5.1,.29*(join-old))
    sy=old+inset+t*(join-old-inset)
    filtered=gaussian_filter(Q.astype(float),(1.6,1.3,0))
    color=np.stack([map_coordinates(filtered[...,j],[sy,X],order=1,mode='nearest') for j in range(3)],axis=-1)
    relief=(13*(1-t)-18*t*(1-t)+2.5*grain*(1-t)-5*g(1022,272,21,24,0)*(1-t))
    color+=relief[...,None]
    # Antialias only the external edge; A is opaque over B.
    mask=smooth((Y-crest+.45)/soft)*smooth((join-Y)/6.7)*support
    edge=(X>=949)&(X<1109)
    mask*=np.where(edge,smooth((X-949)/6)*smooth((1109-X)/8),0)
    F=np.uint8(np.clip(np.rint(Q*(1-mask[...,None])+color*mask[...,None]),0,255))
    assert np.array_equal(Q[~support],F[~support])
    assert np.array_equal(Q[Y>=join],F[Y>=join])
    yy,xx=np.where(np.any(F!=Q,axis=-1))
    print(n,len(xx),tuple(map(int,[xx.min(),yy.min(),xx.max(),yy.max()])),int(np.sum(mask==1)))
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
panel.save('PIE_CORREA_A_PLANO_OPACO_COTEJO.jpg',quality=82,optimize=True)
