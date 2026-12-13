"""Rebuild the far-side section with separately observed exposed edges."""
from pathlib import Path
src=Path('estudio_correa_a_flanco.py')
exec(src.read_text().split('# 392 fixes')[0])
origin=out[-2][1]; Q=np.array(origin)
# Hand-read from r2: roughly (925,333) at the outer edge, and
# (930,330) at the inside face; the following coordinates are trials.
xk=[920,925,930,935,943,953,966,976]
top0=c(xk,[335,330,324,316,309.5,304,298,292],X)
bot0=c(xk,[338,335,331,323,316.5,313,308,303],X)
w=smooth((974-X)/12)*smooth((X-908)/4)*smooth((Y-285)/12)*smooth((354-Y)/6)
zone=(X>=908)&(X<974)&(Y>=286)&(Y<354)
# Reuse 384's clean underpainting, but go one step below the old tip:
# it has a bright triangular remnant from the study footprint.
lightstrip=g(925,336,7,5,-.83)
land=smooth((Y-(334.4-.71*(X-925))+.5)/1.9)
skin3=sample(X+7.8,Y+4.4)
clean=under*(1-(.80*land*lightstrip)[...,None])+skin3*(.80*land*lightstrip)[...,None]
result=[('Referencia anclada',r2),('392 · control',origin)]
for n,label,split,sh in [
 (403,'Aristas con la curva observada',0,0),
 (404,'Piel interrumpe dos aristas',1,0),
 (405,'Plano interior hasta el solape',1,1)]:
    lo=bot0-split*2.7*g(929,334,5,11,0)
    t=np.clip((Y-top0)/np.maximum(1,lo-top0),0,1)
    tip=925+4*t*split
    ap=smooth((X-tip)/2.8)*smooth((Y-top0+.6)/1.65)*smooth((lo+.7-Y)/1.4)
    layer=sample(1005+(X-951)*.24,285+9*t)
    layer+=(2.3*tex-((15+t*11) if sh else (9+t*8))*t)[...,None]
    F0=clean*(1-ap[...,None])+layer*ap[...,None]
    F=np.uint8(np.clip(np.rint(Q*(1-w[...,None]*zone[...,None])+F0*w[...,None]*zone[...,None]),0,255))
    assert np.array_equal(Q[~zone],F[~zone])
    yy,xx=np.where(np.any(F!=Q,axis=-1));print(n,len(xx),tuple(map(int,[xx.min(),yy.min(),xx.max(),yy.max()])))
    result.append((f'{n} · {label}',Image.fromarray(F)))
panel=Image.new('RGB',(960,760),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(result):
    x,y=i%3*320+6,i//3*380+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(r2,m,.5)]):
        panel.paste(q.crop((909,292,973,351)).resize((148,125)),(x+75,y+20+j*126))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((137,82)),(x+55,y+280))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+206,y+309))
panel.save('PIE_CORREA_A_DOBLE_OCULTACION_COTEJO.jpg',quality=82,optimize=True)
