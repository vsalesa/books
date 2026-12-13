"""One-piece vertical remap of B from the study only; original used for comparison."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Independently registered view')[0])
p=Image.open('PIE_CORREA_A2_EMPALME_CAPA.png').convert('RGBA')
study=base.copy();study.paste(p,(922,281),p)
A=np.array(study)
ref=aligned.transform(study.size,Image.Transform.AFFINE,(1,0,27,0,1,-1),resample=Image.Resampling.BICUBIC)
from scipy.ndimage import map_coordinates
def curve(a,b,z):return PchipInterpolator(a,b)(np.clip(z,a[0],a[-1]))
x=[1060,1075,1090,1100,1120,1140,1160,1177,1190]
hi=curve(x,[270,268,267.2,267.8,269,272.6,278,285,294],X)
lo=curve(x,[277,279,280.6,281.2,282.7,288,294.2,300,306],X)
ae=curve([251,259,267,274,282,291,299,309],[1047,1054,1064,1074,1086,1092,1092,1085],Y)
gate=smooth((X-ae-1)/2.5)*smooth((X-1061)/12)*smooth((1189-X)/24)
zone=((X>=1061)&(X<=1189)&(Y>=255)&(Y<=313)&(X>ae+1))
out=[('Referencia anclada',ref),('312 · control',study)]
for n,name,h,l in [(350,'sube solo arista superior',4,0),(351,'reparte ancho entre dos aristas',3,3),(352,'crece hacia arista inferior',1,5),(353,'ajuste a tres secciones',5,4)]:
    mod=gate*zone
    if n==353: mod*=.64+.36*np.exp(-((X-1107)/26)**2)
    a=hi-h*mod;b=lo+l*mod
    # Resample both borders and their surroundings together so an old edge cannot remain.
    sy=np.where(Y<a,Y+(hi-a)*smooth((Y-(a-8))/8),np.where(Y>b,Y+(lo-b)*smooth(((b+8)-Y)/8),hi+(Y-a)*(lo-hi)/(b-a)))
    sy=np.where(zone,sy,Y)
    P=np.stack([map_coordinates(A[...,c],(sy,X),order=1,mode='nearest') for c in range(3)],axis=-1)
    assert np.array_equal(P[~zone],A[~zone])
    dy,dx=np.where(np.any(P!=A,axis=-1));print(n,len(dx),(dx.min(),dy.min(),dx.max(),dy.max()))
    if n==353:
        for xx in [1095,1110,1130]:
            print('width',xx,round(float(lo[273,xx]-hi[273,xx]),2),round(float(b[273,xx]-a[273,xx]),2))
    out.append((f'{n} · {name}',Image.fromarray(P)))
im=Image.new('RGB',(960,790),'#f4ede3')
d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%3*320+7,i//3*395+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate([m,Image.blend(ref,m,.5)]):
        im.paste(q.crop((1038,254,1190,307)).resize((304,106)),(x,y+20+j*107))
    im.paste(m.crop((873,250,1210,431)).resize((225,120)),(x+40,y+235))
    q=(r if i==0 else m).copy();q.thumbnail((95,46));im.paste(q,(x+104,y+350))
im.save('PIE_CORREA_B_PERFIL_CONTINUO_COTEJO.jpg',quality=78,optimize=True)
