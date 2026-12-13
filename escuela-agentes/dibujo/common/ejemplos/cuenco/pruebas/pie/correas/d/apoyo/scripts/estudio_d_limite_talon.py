"""From prepared pie-correas staging: python SCRIPT original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png."""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
base = np.asarray(panels[3][1])
# Two near-side sole landmarks register only the top supporting face, not the silhouette.
cs0,cs1=complex(1222,341),complex(1286,325)
rs0,rs1=complex(1224,346),complex(1290,333)
z=(rs1-rs0)/(cs1-cs0); p=rs0-z*cs0
local=aligned.transform(aligned.size,Image.Transform.AFFINE,
    (z.real,-z.imag,p.real,z.imag,z.real,p.imag),resample=Image.Resampling.BICUBIC)
Y,X=np.indices(base.shape[:2])
edge=np.interp(Y,[291,299,306,313,319,323],[1261,1256,1250,1241,1237,1235])
dist=edge-X
# Stay on the skin side. The sewn return, cord and sole are unmodified.
zone=(Y>=295)&(Y<=321)&(X>=1236)&(dist>2)&(dist<15)
margin=smooth((Y-295)/5)*smooth((321-Y)/4)*smooth((dist-2)/2.5)*smooth((15-dist)/4)*zone
bs=base.astype(float)
variants=[('Original · anclaje local',local),('452 · Control',Image.fromarray(base))]
for label,span,amount,gap in [('539 · Sombra lateral suave',5.7,14,0),('540 · Contacto estrecho',2.45,22,0),('541 · Contacto interrumpido',3.3,25,.75)]:
    modulation=(1-gap*np.exp(-.5*((Y-307)/2.9)**2))
    change=margin*amount*modulation*np.exp(-.5*((dist-5.3)/span)**2)
    arr=np.uint8(np.clip(np.rint(bs-change[...,None]),0,255))
    assert np.array_equal(arr[~zone],base[~zone])
    assert np.any(arr!=base)
    print(label,int(np.count_nonzero(np.any(arr!=base,axis=-1))))
    variants.append((label,Image.fromarray(arr)))
crop=(1203,282,1307,362)
foot=(876,175,1310,434)
sheet=Image.new('RGB',(1260,820),'#f4ede3')
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for i,(label,m) in enumerate(variants):
    x,y=i%3*420+10,i//3*410
    draw.text((x+12,y+7),label,fill='#38291f',font=font)
    for j,q in enumerate([m,Image.blend(local,m,.5)]):
        sheet.paste(q.crop(crop).resize((190,146)),(x+10+j*196,y+40))
    draw.text((x+220,y+195),'50 %',fill='#38291f',font=font)
    whole=aligned if i==0 else m
    sheet.paste(whole.crop(foot).resize((290,173)),(x+58,y+226))
sheet.save('PIE_CORREA_D_LIMITE_TALON_COTEJO.jpg',quality=84,optimize=True)
