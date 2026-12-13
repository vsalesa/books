"""Carry the opaque study 424 forward by correcting the upper edge only."""
from pathlib import Path
src=Path('estudio_correa_a_plano_opaco.py')
exec(src.read_text().split('for n,label,amount,soft')[0])
for n,label,delta in [
    (424,'Control: cara opaca', [0]*12),
    (427,'Aplanar la cresta', [0,0,0,1.5,4,7,9,7,3,1,0,0]),
    (428,'Aplanar y ganar el lado lejano', [0,-5,-8,-6,-2,4,8,7,3,0,0,0]),
    (429,'Cresta inclinada al lado lejano', [0,-5,-9,-8,-5,1,7,11,8,4,0,0]),
]:
    crest=old+(.48*(rim-old)+c(xs,delta,X))*fade
    t=np.clip((Y-crest)/np.maximum(1,join-crest),0,1)
    inset=np.minimum(5.1,.29*(join-old))
    sy=old+inset+t*(join-old-inset)
    filtered=gaussian_filter(Q.astype(float),(1.6,1.3,0))
    color=np.stack([map_coordinates(filtered[...,j],[sy,X],order=1,mode='nearest') for j in range(3)],axis=-1)
    relief=13*(1-t)-18*t*(1-t)+2.5*grain*(1-t)-5*g(1022,272,21,24,0)*(1-t)
    color+=relief[...,None]
    mask=smooth((Y-crest+.45)/2.1)*smooth((join-Y)/6.7)*support
    mask*=np.where((X>=949)&(X<1109),smooth((X-949)/6)*smooth((1109-X)/8),0)
    F=np.uint8(np.clip(np.rint(Q*(1-mask[...,None])+color*mask[...,None]),0,255))
    if n==424:
        baseline=F.copy()
    else:
        z=np.any(F!=baseline,axis=-1)
        assert np.array_equal(F[~support],baseline[~support])
        assert np.array_equal(F[(Y>=join)|(X<949)],baseline[(Y>=join)|(X<949)])
        ys,xs_=np.where(z)
        print(n,int(z.sum()),(xs_.min(),ys.min(),xs_.max(),ys.max()))
    rows.append((f'{n} · {label}',Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(rows):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(far_ref,m,.5)]):
        panel.paste(q.crop((921,231,1113,352)).resize((224,141)),(x+45,y+22+j*143))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((207,112)),(x+13,y+314))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+383))
panel.save('PIE_CORREA_A_CRESTA_TENDIDA_COTEJO.jpg',quality=82,optimize=True)
