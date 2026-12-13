"""Reprofile F2 against locally registered nails, without repainting values."""
from pathlib import Path
src=Path('estudio_f2_f3_asientos.py')
exec(src.read_text().split('for n,label,dx,sharp,long')[0])
from scipy.ndimage import map_coordinates
kx=[916,920,924,928,932,936,940,944,948]
toe=np.interp(X,kx,[372,374,376,378,380,381,382,382,381])
zone=(X>=916)&(X<948)&(Y>=370)&(Y<391)
fade=ramp((X-916)/5)*ramp((948-X)/5)*ramp((Y-370)/3)*ramp((391-Y)/4)*zone
rows=[('Referencia anclada',local),('Estudio · control',base)]
for n,label,delta in [
    (445,'Bajar la punta, conservar el giro',[0,1.3,2.1,2.5,2.0,1.3,.5,0,0]),
    (446,'Alargar el lado izquierdo de F2',[0,2.4,3.8,4.0,3.0,1.7,.45,-.5,0]),
    (447,'Equilibrar punta y flanco derecho',[0,1.5,3.0,3.3,2.0,.6,-.6,-1.0,0])
]:
    dy=fade*np.interp(X,kx,delta)*np.exp(-.5*((Y-toe)/5.2)**2)
    F=np.uint8(np.clip(np.rint(np.stack([map_coordinates(Q[...,j].astype(float),
                         [Y-dy,X],order=1,mode='nearest') for j in range(3)],axis=-1)),0,255))
    assert np.array_equal(F[~zone],Q[~zone])
    yy,xx=np.where(np.any(F!=Q,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()),round(float(dy.max()),2))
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
panel.save('PIE_F2_APOYO_SILUETA_COTEJO.jpg',quality=82,optimize=True)
