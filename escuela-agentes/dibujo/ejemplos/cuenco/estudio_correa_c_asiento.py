from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Independently registered view')[0])
p=Image.open('PIE_CORREA_A2_EMPALME_CAPA.png').convert('RGBA')
study=base.copy();study.paste(p,(922,281),p)
# Local similarity keeps width/angle differences visible; only the panel uses the reference.
c0,c1=complex(1123,189),complex(1242,217)
r0,r1=complex(1109,189),complex(1233,226)
z=(r1-r0)/(c1-c0);off=r0-z*c0
ref=aligned.transform(study.size,Image.Transform.AFFINE,(z.real,-z.imag,off.real,z.imag,z.real,off.imag),resample=Image.Resampling.BICUBIC)
A=np.array(study);rng=np.random.default_rng(354)
def interp(xs,ys,axis):return PchipInterpolator(xs,ys)(np.clip(axis,xs[0],xs[-1]))
lower=interp([1124,1136,1150,1170,1190,1210,1232],[191,194,199,205,212,217,222],X)
dist=Y-lower
env=smooth((X-1123)/11)*smooth((1233-X)/20)
seat=env*smooth((dist-.15)/1)*np.exp(-np.maximum(dist,0)/2.8)
axis=interp([194,200,209,221,228],[1124,1119,1112,1102,1092],Y)
end=smooth((Y-193)/3)*smooth((225-Y)/7)
ridge=X-axis
ret=end*smooth((ridge+2.6)/1.2)*smooth((2.35-ridge)/1.5)
sizes=[(354,'apoyo bajo C',-33*seat),(355,'retorno en el flanco',-47*ret),(356,'retorno afinado al borde',-45*end*smooth((ridge+3.1)/1.6)*smooth((1.1-ridge)/1.3)),(357,'apoyo y retorno corto',-25*seat-36*ret*smooth((220-Y)/5))]
limits=(X>=1089)&(X<1233)&(Y>=191)&(Y<236)
out=[('Referencia anclada',ref),('312 · control',study)]
for n,name,v in sizes:
    mask=limits*(v!=0)
    grain=rng.normal(size=A.shape[:2])*np.minimum(1,np.abs(v)/17)
    arr=np.uint8(np.clip(np.rint(A+(limits*(v+grain))[...,None]),0,255))
    assert np.array_equal(A[~mask],arr[~mask])
    dy,dx=np.where(np.any(arr!=A,axis=-1));print(n,len(dx),(dx.min(),dy.min(),dx.max(),dy.max()))
    out.append((f'{n} · {name}',Image.fromarray(arr)))
im=Image.new('RGB',(960,790),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%3*320+7,i//3*395+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate([m,Image.blend(ref,m,.5)]):
        im.paste(q.crop((1087,177,1254,234)).resize((304,104)),(x,y+20+j*107))
    mfoot=(aligned if i==0 else m)
    im.paste(mfoot.crop((876,175,1310,434)).resize((205,118)),(x+49,y+235))
    q=(r if i==0 else m).copy();q.thumbnail((95,46));im.paste(q,(x+104,y+350))
im.save('PIE_CORREA_C_ASIENTO_COTEJO.jpg',quality=78,optimize=True)
