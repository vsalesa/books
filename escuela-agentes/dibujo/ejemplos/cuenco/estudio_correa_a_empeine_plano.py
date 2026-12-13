"""Reshape the tonal planes of the skin below A while preserving leather."""
from pathlib import Path
src=Path('estudio_correa_a_cruce_central.py')
exec(src.read_text().split('for n,label,drop')[0])
# In the reference a light triangular plane, not a second strap, sits
# below the arch. The skin broadens down-right from the convergence near x1030.
start=c([959,975,992,1010,1030,1045],[325,321,314,307,300,299],X)
leather=c([955,972,988,1004,1023,1039,1053],[316,309,304,302,302,306,317],X)
ds=Y-start
keep=smooth((Y-leather-1.1)/3.2)
limits=(X>958)&(X<1050)&(Y>299)&(Y<343)
shape=smooth((X-958)/13)*smooth((1050-X)/21)*smooth((343-Y)/13)*limits*keep
rear=np.exp(-.5*((ds+2.6)/4.2)**2)
front=np.exp(-.5*((ds-5.8)/6.7)**2)
# Reduce the existing flat bright patch only on the unbroken skin plane.
v=.299*Q[...,0]+.587*Q[...,1]+.114*Q[...,2]
old_high=smooth((v-166)/52)*g(1027,324,20,10,.08)
for n,label,b,d,h in [
    (418,'Gradiente oblicuo de la piel',12,12,0),
    (419,'Plano unido sin claro aislado',14,14,18),
    (420,'Giro irregular, oscuro más ancho',10,20,14)]:
    modulation=(1-.23*g(980,332,5,11,0)) if n==420 else 1
    delta=shape*(b*front-d*rear*modulation-h*old_high)
    f=np.uint8(np.clip(np.rint(Q.astype(float)+delta[...,None]),0,255))
    assert np.array_equal(f[shape==0],Q[shape==0])
    yy,xx=np.where(np.any(f!=Q,axis=-1))
    print(n,len(xx),tuple(map(int,[xx.min(),yy.min(),xx.max(),yy.max()])))
    result.append((f'{n} · {label}',Image.fromarray(f)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(result):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(far_ref,m,.5)]):
        panel.paste(q.crop((951,273,1077,345)).resize((223,109)),(x+45,y+22+j*111))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((248,148)),(x+25,y+253))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+224,y+386))
panel.save('PIE_CORREA_A_EMPEINE_PLANO_COTEJO.jpg',quality=82,optimize=True)
