"""Reproducible A/B overlap studies, restricted to B's visible start."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Independently registered view')[0])
p=Image.open('PIE_CORREA_A2_EMPALME_CAPA.png').convert('RGBA')
study=base.copy();study.paste(p,(922,281),p)
B=np.array(study); A=B
# Translate the reference at the lower junction; don't warp its width to the study.
ref2=aligned.transform(study.size,Image.Transform.AFFINE,(1,0,27,0,1,-1),resample=Image.Resampling.BICUBIC)
def bcurve(xs,ys,axis):return PchipInterpolator(xs,ys)(np.clip(axis,xs[0],xs[-1]))
left=bcurve([282,288,295,301,307,312],[1056,1060,1064,1071,1076,1083],Y)
top=bcurve([1056,1062,1072,1085,1098,1110,1120],[286,284,282,281.5,281.7,282.7,285],X)
bot=bcurve([1056,1072,1080,1092,1107,1120],[303,306,309,308.7,309,311],X)
edge=X-left
face=smooth((Y-top-.25)/1.3)*smooth((bot-Y+.0)/1.2)*smooth((edge-.65)/1.25)
safe=(X>=1058)&(X<=1120)&(Y>=281)&(Y<=312)
rng=np.random.default_rng(345); noise=rng.normal(size=A.shape[:2])
fiber=gaussian_filter(noise,(.65,2.4));fiber=np.clip(fiber/(fiber.std()+1e-8),-2.8,2.8)
shade=np.exp(-np.maximum(edge,0)/4.3)
taper=smooth((Y-top)/4)*smooth((bot-Y)/6)
lip=np.exp(-.5*((Y-bot+1.5)/1.02)**2)*smooth((edge-4)/8)
acc=face*(5.2*fiber+2*noise)*smooth((1120-X)/18)
tests=[
 (345,'Contacto estrecho en B',-28*face*shade),
 (346,'Sombra más corta y desigual',-30*face*shade*taper*(.74+.12*fiber)),
 (347,'Canto bajo sin ribete',face*(-19*shade+9*lip)*smooth((1120-X)/20)),
 (348,'Contacto y poro del cuero',-25*face*shade*taper+acc),
]
# 349 tests the missing shoulder on a wider scope than the contact-only mask.
from scipy.ndimage import map_coordinates
shoulder=4.4*smooth((X-1066)/12)*smooth((1139-X)/24)
high=bcurve([1060,1072,1085,1098,1110,1120,1139],[285,282,281.5,281.7,282.7,285,290],X)
newtop=high-shoulder
spread=smooth((Y-newtop+.1)/1.35)*smooth((high+3-Y)/2.6)*smooth((edge-2)/2.6)
spread*=((X>=1066)&(X<=1139)&(Y>=275)&(Y<=292))
sample_y=np.maximum(Y+shoulder,high+1.6)
paint=np.stack([map_coordinates(A[...,ch].astype(float),[sample_y,X],order=1,mode='nearest') for ch in range(3)],axis=-1)
out=[('Original: ancla local A/B',ref2),('Control: estudio 312',study)]
for n,label,v in tests:
    arr=np.uint8(np.clip(np.rint(A+(safe*v)[...,None]),0,255))
    y,x=np.nonzero(np.any(arr!=A,axis=-1));print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    assert np.array_equal(arr[~safe],A[~safe])
    assert np.array_equal(arr[edge<=.65],A[edge<=.65])
    out.append((f'{n} · {label}',Image.fromarray(arr)))
arr=np.uint8(np.clip(np.rint(A*(1-spread[...,None])+paint*spread[...,None]),0,255))
y,x=np.nonzero(np.any(arr!=A,axis=-1));print(349,len(x),(x.min(),y.min(),x.max(),y.max()))
assert 1066<=x.min()<=x.max()<=1139 and 275<=y.min()<=y.max()<=292
assert np.array_equal(arr[edge<=2],A[edge<=2])
out.append(('349 · Hombro más ancho',Image.fromarray(arr)))
w=262;im=Image.new('RGB',(4*w,835),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%4*w+8,i//4*415+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate((m,Image.blend(ref2,m,.5))):
        im.paste(q.crop((1038,272,1138,323)).resize((244,102),Image.Resampling.LANCZOS),(x,y+20+j*103))
    im.paste(m.crop((873,270,1205,431)).resize((244,112),Image.Resampling.LANCZOS),(x,y+226))
    q=(r if i==0 else m).copy();q.thumbnail((150,72),Image.Resampling.LANCZOS);im.paste(q,(x+47,y+340))
im.save('PIE_CORREAS_AB_SOLAPE_COTEJO.jpg',quality=78,optimize=True)
