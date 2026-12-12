"""Rebuild the small ankle return at the visible flank; no reference pigment enters the study."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Independently registered view')[0])
p=Image.open('PIE_CORREA_A2_EMPALME_CAPA.png').convert('RGBA')
study=base.copy();study.paste(p,(922,281),p)
c0,c1=complex(1123,189),complex(1242,217)
r0,r1=complex(1109,189),complex(1233,226)
z=(r1-r0)/(c1-c0);off=r0-z*c0
ref=aligned.transform(study.size,Image.Transform.AFFINE,(z.real,-z.imag,off.real,z.imag,z.real,off.imag),resample=Image.Resampling.BICUBIC)
A=np.array(study);rng=np.random.default_rng(358)
from scipy.ndimage import map_coordinates
rows=[191,195,201,207,214,220,226,231]
def cb(v):return PchipInterpolator(rows,v)(np.clip(Y,rows[0],rows[-1]))
outer=cb([1124,1126,1124,1121,1116,1110,1103,1092])
inner=cb([1129,1133,1131,1128,1124,1119,1111,1097])
roi=(X>=1091)&(X<=1136)&(Y>=191)&(Y<=231)
out=[('Referencia anclada',ref),('312 · control',study)]
for n,name,h,l,length in [(358,'abraza la silueta',0,0,231),(359,'canto algo más detrás',-2,-1,229),(360,'avanza sobre el lado visto',.5,2,229),(361,'raíz ancha, salida corta',-1,2.5,223),(362,'retorno con raíz oculta',0,1.3,231)]:
    w=(inner+l)-(outer+h);u=np.clip((X-outer-h)/w,0,1)
    v=smooth((X-outer-h+.55)/1.35)*smooth((inner+l-X+.25)/1.5)
    v*=smooth((Y-(191+.30*(X-1123)))/3)*smooth((length-Y)/5)*roi
    # Draw with mapped stock from the existing visible leather; use none of the reference pixels.
    ix=1134+(Y-191)*.49; iy=184+(ix-1134)*.26+u*5
    stock=np.stack([map_coordinates(A[...,j].astype(float),[iy,ix],order=1,mode='nearest') for j in range(3)],axis=-1)
    stock+=(-8+12*np.sin(u*np.pi)+rng.normal(size=u.shape)*1.5)[...,None]
    work=A.astype(float)
    if n==362:
        # Keep the new root under C and remove only the diagonal ghost from the earlier study.
        v=np.maximum(v, smooth((X-outer+1.4)/1.35)*smooth((inner+1.3-X)/1.3)*smooth((195.2-Y)/2.8)*roi)
        ghost=cb([1137,1136,1130,1124,1116,1110,1103,1092])
        sup=smooth((Y-193)/3)*smooth((215-Y)/6)*np.exp(-.5*((X-ghost)/1.45)**2)*roi
        skin=np.stack([map_coordinates(work[...,j],[Y,X+5],order=1,mode='nearest') for j in range(3)],axis=-1)
        work=work*(1-sup[...,None])+skin*sup[...,None]
    F=np.uint8(np.clip(np.rint(work*(1-v[...,None])+stock*v[...,None]),0,255))
    assert np.array_equal(A[~roi],F[~roi])
    dy,dx=np.where(np.any(F!=A,axis=-1));print(n,len(dx),(dx.min(),dy.min(),dx.max(),dy.max()))
    out.append((f'{n} · {name}',Image.fromarray(F)))
im=Image.new('RGB',(1280,790),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%4*320+7,i//4*395+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate([m,Image.blend(ref,m,.5)]):
        im.paste(q.crop((1087,177,1167,237)).resize((225,110)),(x+38,y+20+j*111))
    mfoot=(aligned if i==0 else m)
    im.paste(mfoot.crop((876,175,1310,434)).resize((190,110)),(x+56,y+244))
    q=(r if i==0 else m).copy();q.thumbnail((86,42));im.paste(q,(x+109,y+354))
im.save('PIE_CORREA_C_CONTORNO_COTEJO.jpg',quality=78,optimize=True)
