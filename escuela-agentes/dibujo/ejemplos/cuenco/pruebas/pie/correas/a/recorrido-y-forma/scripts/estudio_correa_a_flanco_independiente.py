"""Repaint only the near A leather face, preserving adjacent shapes."""
from pathlib import Path
src=Path('estudio_correa_a_plano_opaco.py')
exec(src.read_text().split('panel=')[0])
baseline=np.array(rows[2][1])
yk=[267,283,300,318,337,352,365,376,386,396]
left=c(yk,[1030,1045,1050,1055,1061,1062,1061,1058,1051,1040],Y)
oldright=c(yk,[1057,1065,1076,1085,1090,1094,1096,1096,1090,1073],Y)
add=c(yk,[0,0,4,9,13,16,16,14,9,0],Y)
stitch=403.7-.259*(X-1047)
zone=(X>=1029)&(X<1125)&(Y>=271)&(Y<396)&(Y<stitch)
fade=smooth((Y-271)/17)*smooth((stitch-Y)/4.2)*smooth((396-Y)/3)*zone
panels=[('Referencia anclada',far_ref),('424 · control',Image.fromarray(baseline))]
for n,label,strength,depth in [
    (451,'Ensanche desde la arista firme',.58,4),
    (452,'Flanco amplio, piel inmóvil',.88,6),
    (453,'Flanco más amplio y opaco',1.14,8)
]:
    right=oldright+strength*add
    u=np.clip((X-left)/np.maximum(1,right-left),0,1)
    # Safely sample inside the existing leather, not the skin or its old rim.
    sx=left+2.6+u*np.maximum(2,oldright-left-7)
    color=np.stack([map_coordinates(baseline[...,j].astype(float),
                         [Y,sx],order=1,mode='nearest') for j in range(3)],axis=-1)
    color+=(1.1*grain-depth*smooth((u-.56)/.44)*(1-.4*smooth((Y-367)/15)))[...,None]
    mask=fade*smooth((X-left-1.)/7.6)*smooth((right-X+.4)/1.8)
    F=np.uint8(np.clip(np.rint(baseline*(1-mask[...,None])+color*mask[...,None]),0,255))
    assert np.array_equal(F[~zone],baseline[~zone])
    assert np.array_equal(F[Y>=stitch],baseline[Y>=stitch])
    yy,xx=np.where(np.any(F!=baseline,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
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
panel.save('PIE_CORREA_A_FLANCO_INDEPENDIENTE_COTEJO.jpg',quality=82,optimize=True)
