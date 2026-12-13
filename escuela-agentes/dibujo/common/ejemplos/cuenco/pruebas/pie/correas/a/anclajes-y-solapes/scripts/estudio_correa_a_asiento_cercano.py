"""A near-side support trial: widen the same leather face, not a second strap."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_a_flanco.py')
exec(src.read_text().split('# 392 fixes')[0])
origin=out[-2][1]; Q=np.array(origin)
# Align with two near-side landmarks, not with the far-side copy:
# tip of the small toe and an observable break in the upper sole edge.
p0,p1=complex(1016,375),complex(1105,383)
q0,q1=complex(1015,374),complex(1106,388)
m=(q1-q0)/(p1-p0); off=q0-m*p0
near=aligned.transform(base.size,Image.Transform.AFFINE,
    (m.real,-m.imag,off.real,m.imag,m.real,off.imag),
    resample=Image.Resampling.BICUBIC)
# Translate the exterior profile gradually into the surrounding leather.
# The inner seam is held fixed and the sole stitches are outside the mask.
inner=c([315,335,355,375,392],[1054,1060,1051,1040,1038],Y)
outer=c([315,335,355,375,392],[1091,1091,1085,1072,1054],Y)
soleline=c([1030,1045,1060,1075,1090,1106,1121],
    [399,395,392,388,384,380,377],X)
zone=(X>=1030)&(X<=1121)&(Y>=312)&(Y<soleline)
row=smooth((Y-314)/49)
cross=smooth((X-inner)/np.maximum(8,outer-inner))*smooth((1121-X)/23)
results=[('Referencia local',near),('392 · control',origin)]
for n,name,w,drop,ink in [
 (397,'Ensanche de arista exterior',10,0,0),
 (398,'Plano de cuero al asiento',16,4,0),
 (399,'Asiento con sombra corta',16,4,8)]:
    fall=smooth((soleline-Y)/4)
    dx=w*row*cross*fall*zone
    dy=drop*row*cross*fall*zone
    F0=np.stack([map_coordinates(Q[...,j].astype(float),[Y-dy,X-dx],order=1,mode='nearest') for j in range(3)],axis=-1)
    contact=np.exp(-.5*((X-1066)/12)**2-.5*((Y-(soleline-3.1))/1.8)**2)
    F0-= (ink*contact*cross*zone)[...,None]
    F=np.uint8(np.clip(np.rint(F0),0,255))
    assert np.array_equal(Q[~zone],F[~zone])
    yy,xx=np.where(np.any(F!=Q,axis=-1))
    print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    results.append((f'{n} · {name}',Image.fromarray(F)))
panel=Image.new('RGB',(960,760),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(results):
    x,y=i%3*320+6,i//3*380+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near,m,.5)]):
        panel.paste(q.crop((1024,309,1124,405)).resize((148,125)),(x+75,y+20+j*126))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((137,82)),(x+55,y+280))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+206,y+309))
panel.save('PIE_CORREA_A_ASIENTO_CERCANO_COTEJO.jpg',quality=82,optimize=True)
