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
edge=np.interp(X,[1246,1251,1258,1265,1273,1278],[326,325,323,320,314,308])
dv=edge-Y
along=smooth((X-1246)/5)*smooth((1278-X)/7)
# Study-only internal face. Entire sewn return and the sole below are protected.
zone=(X>=1246)&(X<=1278)&(Y>=299)&(dv>2)&(dv<13)
margin=along*smooth((dv-2)/2.6)*smooth((13-dv)/4.)*zone
bs=base.astype(float)
variants=[('Original · anclaje local',local),('452 · Control',Image.fromarray(base))]
for label,span,amount in [('536 · Claro de cara',3.3,15),('537 · Giro ancho',5.7,18),('538 · Claro que se pierde',4.4,23)]:
    fall=smooth((X-1248)/14) if label.startswith('538') else 1
    change=margin*amount*fall*np.exp(-.5*((dv-7.5)/span)**2)
    arr=np.uint8(np.clip(np.rint(bs+change[...,None]),0,255))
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
sheet.save('PIE_CORREA_D_GIRO_APOYO_COTEJO.jpg',quality=84,optimize=True)
