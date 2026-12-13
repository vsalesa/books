"""Far-side seating: vary occlusion direction with the 424 crown locked."""
from pathlib import Path
src=Path('estudio_correa_a_plano_opaco.py')
exec(src.read_text().split('panel=')[0])
baseline=np.array(rows[2][1])
farzone=(X>=909)&(X<950)&(Y>=295)&(Y<350)
xk=[914,920,925,930,935,943,950]
top=c(xk,[339,333,328,322,316,309.5,305],X)
bot=c(xk,[345,341,335.5,331,323,316.5,314],X)
t=np.clip((Y-top)/np.maximum(1,bot-top),0,1)
fade2=smooth((950-X)/7)*smooth((X-909)/5)*smooth((Y-295)/6)*smooth((350-Y)/5)*farzone
clean=under.copy()
skin=sample(X+7.8,Y+4.4)
repair=.63*g(925,336,7,5,-.83)*smooth((Y-(334.4-.71*(X-925))+.5)/1.9)
clean=clean*(1-repair[...,None])+skin*repair[...,None]
pigment=sample(1005+(X-951)*.24,285+9*t)
pigment+=(2.3*tex-(9+t*8)*t)[...,None]
band=smooth((Y-top+.6)/1.75)*smooth((bot+.7-Y)/1.55)
panels=[('Referencia anclada',far_ref),('424 · control',Image.fromarray(baseline))]
for n,label,seat in [
    (430,'Salida oblicua bajo la piel',929-.98*(Y-330)),
    (431,'Salida tangente al empeine',926-.54*(Y-329)+.035*(Y-329)**2),
    (432,'Salida curva con dos aristas',926+4.2*t-1.6*np.sin(np.pi*t)),
]:
    alpha=band*smooth((X-seat+.55)/2.15)
    out=clean*(1-alpha[...,None])+pigment*alpha[...,None]
    F=np.uint8(np.clip(np.rint(baseline*(1-fade2[...,None])+out*fade2[...,None]),0,255))
    assert np.array_equal(F[~farzone],baseline[~farzone])
    yy,xx=np.where(np.any(F!=baseline,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    panels.append((str(n)+' · '+label,Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(panels):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(far_ref,m,.5)]):
        panel.paste(q.crop((909,295,970,352)).resize((137,123)),(x+83,y+22+j*125))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((210,125)),(x+13,y+279))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_CORREA_A_TANGENCIA_LEJANA_COTEJO.jpg',quality=82,optimize=True)
