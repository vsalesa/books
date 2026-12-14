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
# Follow only the exposed lower leather plane; do not extend it behind the heel.
y0=np.interp(X,[1241,1247,1255,1263,1271,1277,1282],[333,332,329.8,327,323.1,318.7,313.3])
d=Y-y0
bs=base.astype(float)
lum=bs.mean(axis=-1)
zone=(X>=1241)&(X<=1282)&(d>=-6)&(d<=3)&(lum<125)
margin=smooth((X-1241)/8)*smooth((1282-X)/6)*smooth((d+6)/2)*smooth((3-d)/2)*zone
variants=[('Original · anclaje local',local),('452 · Control',Image.fromarray(base))]
for label,span,amount,gap in [('578 · Cara amplia',3.2,20,0),('579 · Giro de valor',2.45,25,.5),('580 · Asiento degradado',2.0,24,.8)]:
    modulation=(1-gap*np.exp(-.5*((X-1255)/3.3)**2))
    peak=-1.9 if gap<.8 else -2.6+(X-1241)*.07
    change=margin*amount*modulation*np.exp(-.5*((d-peak)/span)**2)*smooth((125-lum)/25)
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
sheet.save('PIE_CORREA_D_CARA_INFERIOR_COTEJO.jpg',quality=84,optimize=True)
