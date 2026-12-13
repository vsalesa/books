"""Combine separately tested ends; isolate the remaining far-side contact."""
from pathlib import Path
src=Path('estudio_correa_a_doble_ocultacion.py')
exec(src.read_text().split('panel=')[0])
far=np.array(result[3][1])
far_ref=r2
src=Path('estudio_correa_a_junta_suela.py')
exec(src.read_text().split('panel=')[0])
close=np.array(result[3][1])
near_ref=near
assert np.array_equal(Q[:,974:1026],far[:,974:1026])
assert np.array_equal(Q[:,974:1026],close[:,974:1026])
joined=far.copy();joined[:,1026:]=close[:,1026:]
def ramp(ycoords,xcoords):
    return c(xcoords,ycoords,X)
junction=ramp([339,336.2,333.4,330.9,325.7],[917,921,926,931,936])
distance=Y-junction
floor=(X>=916)&(X<940)&(Y>=320)&(Y<350)
plane=smooth((distance+.4)/1.9)*g(926,336.5,6.1,3.8,-.52)*floor
rim=gaussian_filter(plane,(.53,.61))*(distance>-.5)*floor
current=np.array(joined,dtype=float)
sample_skin=np.stack([map_coordinates(Q[...,j].astype(float),[Y+2.7,X+8.5],order=1,mode='nearest') for j in range(3)],axis=-1)
panel_rows=[('Referencia',aligned),('392 · control',origin)]
for n,name,k,depth in [
 (406,'Ambos apoyos, sin retoque',0,0),
 (407,'Claro sustituido por piel',.78,0),
 (408,'Piel y bisagra en sombra',.72,12)]:
    pigment=current*(1-(k*plane)[...,None])+sample_skin*(k*plane)[...,None]-(depth*rim)[...,None]
    f=np.uint8(np.clip(np.rint(pigment),0,255))
    assert np.array_equal(f[~floor],joined[~floor])
    print(n,int(np.any(f!=Q,axis=-1).sum()),int(np.any(f!=joined,axis=-1).sum()))
    panel_rows.append((f'{n} · {name}',Image.fromarray(f)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(panel_rows):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,(box,ref) in enumerate([((909,292,973,351),far_ref),((1024,322,1129,411),near_ref)]):
        crop=ref if i==0 else m
        for k,q in enumerate([crop,Image.blend(ref,crop,.5)]):
            panel.paste(q.crop(box).resize((147,103)),(x+153*j,y+22+k*106))
    panel.paste(m.crop((876,175,1310,434)).resize((272,162)),(x+20,y+239))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+223,y+388))
panel.save('PIE_CORREA_A_AMBOS_LADOS_COTEJO.jpg',quality=82,optimize=True)
