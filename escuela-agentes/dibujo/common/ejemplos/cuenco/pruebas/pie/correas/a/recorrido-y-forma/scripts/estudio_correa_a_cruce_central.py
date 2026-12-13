"""Test the space under the crown of strap A and its junction with B."""
from pathlib import Path
src=Path('estudio_correa_a_ambos_lados.py')
exec(src.read_text().split('def ramp')[0])
Q=joined
# Approximate hand-read pairs from the reference (lower A edge, next
# sloping edge underneath), mapped with the far-side similarity.
# x:              980    1000    1020
# reference y:   303/318  299/309  297/300
# control y:     305/319  301/312  301/-- (no continuous edge)
result=[('Referencia anclada',far_ref),('406 · control',Image.fromarray(Q))]
xs=[956,970,985,999,1017,1032,1047,1058,1071]
crest=c(xs,[308,301,294,290,286,283,282.7,289,304],X)
lower=c(xs,[309,306,303,301,300,301,305,312,331],X)
band=smooth((X-956)/23)*smooth((1071-X)/19)
focal=smooth((Y-(crest-12))/11)*smooth(((lower+15)-Y)/13)
footline=c([964,979,994,1008,1025,1039,1052],[325,319,313,308,302,299,301],X)
sep=(Y-footline)
overlap=(X>=964)&(X<=1052)&(Y>=300)&(Y<=325)
slope=smooth((X-964)/14)*smooth((1048-X)/16)
press=np.exp(-.5*((sep-1.6)/2.3)**2)*slope*overlap
pause=np.exp(-.5*((sep+1.6)/2.7)**2)*slope*overlap
for n,label,drop,light,shade in [
    (409,'Corona más baja',6,0,0),
    (410,'Plano oblicuo bajo la A',0,4,16),
    (411,'Corona y plano combinados',4,3,14)]:
    dy=drop*band*focal
    source=np.stack([map_coordinates(Q[...,j].astype(float),[Y-dy,X],order=1,mode='nearest') for j in range(3)],axis=-1)
    # Restrict the tonal cue to the skin-side area: no second leather strip.
    leather_edge=lower+drop*band
    skin=smooth((Y-leather_edge)/2)
    F=np.uint8(np.clip(np.rint(source+(skin*(light*pause-shade*press))[...,None]),0,255))
    zone=(band*focal>0)|overlap
    assert np.array_equal(Q[~zone],F[~zone])
    yy,xx=np.where(np.any(F!=Q,axis=-1));print(n,len(xx),tuple(map(int,[xx.min(),yy.min(),xx.max(),yy.max()])))
    result.append((f'{n} · {label}',Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(result):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(far_ref,m,.5)]):
        panel.paste(q.crop((956,268,1082,331)).resize((223,109)),(x+45,y+22+j*111))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((248,148)),(x+25,y+253))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+224,y+386))
panel.save('PIE_CORREA_A_CRUCE_CENTRAL_COTEJO.jpg',quality=82,optimize=True)
