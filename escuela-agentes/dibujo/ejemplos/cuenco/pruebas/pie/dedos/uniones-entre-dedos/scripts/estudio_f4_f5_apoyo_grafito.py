"""Separate paper tooth and junction/contact shadow, preserving nail and silhouette."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Independently registered view')[0])
p=Image.open('PIE_CORREA_A2_EMPALME_CAPA.png').convert('RGBA')
study=base.copy();study.paste(p,(922,281),p)
B=np.array(study); A=B
a1,a2=complex(999,389),complex(1039,391)
b1,b2=complex(1004,390),complex(1041,391)
k=(a2-a1)/(b2-b1);o=a1-k*b1
r2=aligned.transform(study.size,Image.Transform.AFFINE,(k.real,-k.imag,o.real,k.imag,k.real,o.imag),resample=Image.Resampling.BICUBIC)
# Observe the junction separately from the nail: the contact shadow opens to the sole,
# without painting a line into the upper part of the junction.
safe=(X>=988)&(X<=1050)&(Y>=363)&(Y<=399)
nail=((X-1019)/9.6)**2+((Y-379)/8.8)**2
outside=smooth((nail-1.03)/.7)
junction=g(1004,390,5.1,1.60,-.18)
spread=g(1008,392,9,1.70,.03)
heel=smooth((Y-384)/3)*smooth((397-Y)/2)
short=-17*junction*heel
wrap=(-16*junction-10*spread)*heel+4*g(1009,388.5,4.0,1.05,.34)*heel
# Simulated hard pencil: small preserved paper gaps inside broad uneven pressure.
rng=np.random.default_rng(333)
small=rng.normal(size=A.shape[:2]);soft=gaussian_filter(rng.normal(size=A.shape[:2]),(1.35,1.8))
soft=np.clip(soft/(soft.std()+1e-8),-2,2)
gr=(np.maximum(small-.45,0)*7-np.maximum(.5-small,0)*3.2)*(1+.23*soft)
skin=g(1030,374,13,8,-.4)*smooth((1049-X)/8)*smooth((Y-362)/5)*smooth((388-Y)/3)*outside
tests=[(333,'Apoyo corto',short),(334,'Sombra que abre a la suela',wrap),(335,'Grafito en el lateral',gr*skin),(336,'Apoyo + grafito separado',wrap+gr*skin)]
out=[('Original: encaje local',r2),('Control: estudio 312',study)]
for n,label,v in tests:
    arr=np.uint8(np.clip(np.rint(A+(safe*v*np.where(Y<387,outside,1))[...,None]),0,255))
    y,x=np.nonzero(np.any(arr!=A,axis=-1));print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    assert np.array_equal(arr[~safe],A[~safe])
    assert np.array_equal(arr[(nail<1.03)&(Y<387)],A[(nail<1.03)&(Y<387)])
    out.append((f'{n} · {label}',Image.fromarray(arr)))
w=262;im=Image.new('RGB',(3*w,835),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%3*w+8,i//3*415+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate((m,Image.blend(r2,m,.5))):
        im.paste(q.crop((969,359,1058,405)).resize((244,102),Image.Resampling.LANCZOS),(x,y+20+j*103))
    im.paste(m.crop((873,275,1134,431)).resize((215,112),Image.Resampling.LANCZOS),(x+15,y+226))
    q=(r if i==0 else m).copy();q.thumbnail((150,72),Image.Resampling.LANCZOS);im.paste(q,(x+47,y+340))
im.save('PIE_F4_F5_APOYO_GRAFITO_COTEJO.jpg',quality=78,optimize=True)
