"""Re-register both edges of A's near flank together from observed sections."""
from pathlib import Path
src=Path('estudio_correa_a_plano_opaco.py')
exec(src.read_text().split('panel=')[0])
baseline=np.array(rows[2][1])
# Read at matching y: around y350 the near face in the original spans
# x1068..1112; in 424 it spans roughly x1058..1088. The discrepancy is
# a shift AND a change of width, not an extra patch at the near tip.
yk=[252,280,300,320,345,365,380,388,396]
cent=c(yk,[1039,1047,1060,1070,1073,1077,1080,1075,1070],Y)
rise=c(yk,[0,0,1.3,4,8.5,12,13,9,0],Y)
broad=c(yk,[0,0,.03,.14,.29,.30,.28,.18,0],Y)
localzone=(X>=1020)&(X<1140)&(Y>=270)&(Y<396)
fade=smooth((X-1020)/24)*smooth((1140-X)/19)*localzone
panels=[('Referencia anclada',far_ref),('424 · control',Image.fromarray(baseline))]
for n,label,s,t in [
   (448,'Mover las dos aristas',.80,0),
   (449,'Mover y ensanchar el flanco',1.0,1.0),
   (450,'Giro más ancho hacia el asiento',1.20,1.50)
]:
    newx=X-fade*(s*rise+t*broad*(X-cent))
    F=np.uint8(np.clip(np.rint(np.stack([map_coordinates(baseline[...,j].astype(float),
                         [Y,newx],order=1,mode='nearest') for j in range(3)],axis=-1)),0,255))
    assert np.array_equal(F[~localzone],baseline[~localzone])
    yy,xx=np.where(np.any(F!=baseline,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()),round(float(np.max(X-newx)),2))
    panels.append((str(n)+' · '+label,Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(panels):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(far_ref,m,.5)]):
        panel.paste(q.crop((909,225,1130,411)).resize((156,132)),(x+81,y+22+j*134))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((210,125)),(x+13,y+295))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_CORREA_A_TRASLACION_FLANCO_COTEJO.jpg',quality=82,optimize=True)
