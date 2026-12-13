"""From prepared pie-correas staging: python SCRIPT original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png."""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
base = np.asarray(panels[3][1])
Y,X=np.indices(base.shape[:2])
ys=[285,300,318,337,352,365,376,388]
le=np.interp(Y,ys,[1046,1050,1055,1061,1062,1061,1058,1048])
ri=np.interp(Y,ys,[1065,1079,1093,1101,1108,1110,1108,1097])
seam=403.7-.259*(X-1047)
zone=(Y>=305)&(Y<=382)&(X>le+9)&(X<ri-8)&(Y<seam-8)
mask=smooth((Y-305)/13)*smooth((382-Y)/10)*smooth((X-le-9)/4)*smooth((ri-X-8)/4)*smooth((seam-Y-8)/5)*zone
bs=base.astype(float)
# Remove the horizontal gloss already in 452 before adding another optical signal.
smooth_h=gaussian_filter(bs,(2.5,0.65,0))
mute=bs+.69*mask[...,None]*(smooth_h-bs)
def oblique(cx,cy,s,t,theta):
    x,y=X-cx,Y-cy
    u=np.cos(theta)*x+np.sin(theta)*y
    v=-np.sin(theta)*x+np.cos(theta)*y
    return np.exp(-.5*((u/s)**2+(v/t)**2))
# Macro wear has unequal islands on the broad face, not highlights along the stitch.
forms=(.90*oblique(1074,327,3.8,7.2,-.26)+1.15*oblique(1087,345,5.9,8.5,-.35)+
       .8*oblique(1078,356,3.7,5.9,-.47)+.95*oblique(1092,368,3.4,6.8,-.25)-
       .54*oblique(1087,361,4.0,5.9,-.4))
rng=np.random.default_rng(26542)
raw=gaussian_filter(rng.normal(size=mask.shape),(1.2,.65))
raw/=raw[zone].std()
fragments=np.clip(raw,-1.7,1.7)*np.clip(forms,.08,1.1)
variants=[('Original anclado',near_ref),('452 · Control',Image.fromarray(base))]
for label,amount,irreg in [('542 · Reducir brillo lineal',0,0),('543 · Reflejos interrumpidos',16,2.1),('544 · Desgaste en la cara',20,4.1)]:
    change=mask*(amount*forms+irreg*fragments)
    arr=np.uint8(np.clip(np.rint(mute+change[...,None]),0,255))
    assert np.array_equal(arr[~zone],base[~zone])
    assert np.any(arr!=base)
    print(label,int(np.count_nonzero(np.any(arr!=base,axis=-1))))
    variants.append((label,Image.fromarray(arr)))
crop=(1037,302,1126,399)
foot=(876,175,1310,434)
sheet=Image.new('RGB',(1260,820),'#f4ede3')
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for i,(label,m) in enumerate(variants):
    x,y=i%3*420+10,i//3*410
    draw.text((x+12,y+7),label,fill='#38291f',font=font)
    for j,q in enumerate([m,Image.blend(near_ref,m,.5)]):
        sheet.paste(q.crop(crop).resize((146,160)),(x+45+j*184,y+34))
    draw.text((x+250,y+197),'50 %',fill='#38291f',font=font)
    whole=aligned if i==0 else m
    sheet.paste(whole.crop(foot).resize((290,173)),(x+58,y+226))
sheet.save('PIE_CORREA_A_REFLEJO_CARA_COTEJO.jpg',quality=84,optimize=True)
