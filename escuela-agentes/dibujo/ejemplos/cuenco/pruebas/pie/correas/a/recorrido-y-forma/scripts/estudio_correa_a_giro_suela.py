"""Model A's turn into the sole with the 452 outline locked."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
exec(src.read_text().split(chr(10)+'panel=')[0])
baseline=np.array(panels[3][1])
right=oldright+.88*add
u=(X-left)/np.maximum(1,right-left)
dist=stitch-Y
zone=(Y>=337)&(dist>2)&(u>.055)&(u<.95)
fade=smooth((Y-337)/16)*smooth((dist-2)/2.6)*smooth((u-.055)/.14)*smooth((.95-u)/.12)*zone
compare=[('Referencia anclada',far_ref),('452 · control',Image.fromarray(baseline))]
for n,label,height,lum,dark in [
    (454,'Luz ancha al curvarse',.47,13,5),
    (455,'Giro más arriba del asiento',.82,19,8),
    (456,'Giro bajo con sombra oblicua',.25,22,10)
]:
    crest=.64-.22*smooth((Y-349)/23)-.10*height
    broad=np.exp(-.5*((u-crest)/.23)**2)*smooth((dist-3)/10)
    down=smooth((Y-350)/31)
    shade=smooth((u-.57)/.35)*(.44+.56*down)+.20*np.exp(-.5*((dist-5.3)/2.3)**2)
    shift=fade*(lum*broad-dark*shade+1.25*grain*down)
    F=np.uint8(np.clip(np.rint(baseline.astype(float)+shift[...,None]),0,255))
    assert np.array_equal(F[~zone],baseline[~zone])
    assert np.array_equal(F[Y>=stitch],baseline[Y>=stitch])
    yy,xx=np.where(np.any(F!=baseline,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()),round(float(shift.max()),2))
    compare.append((str(n)+' · '+label,Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(compare):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(far_ref,m,.5)]):
        panel.paste(q.crop((1024,319,1130,410)).resize((151,130)),(x+85,y+22+j*132))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((210,125)),(x+13,y+291))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_CORREA_A_GIRO_SUELA_COTEJO.jpg',quality=82,optimize=True)
