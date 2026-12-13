"""Model A as a lit face with a thin dark underside, not a solid band."""
from pathlib import Path
src=Path('estudio_correa_a_cruce_central.py')
exec(src.read_text().split('for n,label,drop')[0])
# y distances between visible upper pigment and the darker turn were
# estimated in the aligned reference crop, not taken from its pixels.
topvis=c([960,975,992,1010,1028,1045,1058],[295,290,286,285,282,281,284],X)
botvis=c([960,975,992,1010,1028,1045,1058],[310,306,303,300,301,305,314],X)
span=(X>960)&(X<1058)
lengthfade=smooth((X-960)/18)*smooth((1058-X)/16)*span
inside=smooth((Y-topvis)/2)*smooth((botvis-Y)/1.8)*lengthfade
tau=np.clip((Y-topvis)/np.maximum(1,botvis-topvis),0,1)
surface=gaussian_filter(Q.astype(float),(0.85,1.1,0))
subtle=np.clip(Q.astype(float)-surface,-10,10)
for n,label,sill,light,slope in [
    (412,'Cara clara y giro fino',.64,25,11),
    (413,'Giro interrumpido en el cruce',.70,24,17),
    (414,'Cambio de cara progresivo',.57,22,10)]:
    change=smooth((tau-sill)/.22)
    focus=smooth((X-978)/25)*smooth((1048-X)/14)
    lightmask=1-change
    if n==413:
        focus*=1-.75*g(1032,299,7,30,0)
    if n==414:
        lightmask*=.75+.25*g(994,293,19,17,-.18)
    var=(light*lightmask - slope*change*(.45+.55*focus))*inside
    rgba=Q.astype(float)+var[...,None]+(.17*inside)[...,None]*subtle
    f=np.uint8(np.clip(np.rint(rgba),0,255))
    assert np.array_equal(f[inside==0],Q[inside==0])
    yy,xx=np.where(np.any(f!=Q,axis=-1))
    print(n,len(xx),tuple(map(int,[xx.min(),yy.min(),xx.max(),yy.max()])))
    result.append((f'{n} · {label}',Image.fromarray(f)))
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
panel.save('PIE_CORREA_A_ESPESOR_APARENTE_COTEJO.jpg',quality=82,optimize=True)
