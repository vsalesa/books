"""Test the visible far-side return of study 312, without reconstructing the hidden strap."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Sketch exposed edges')[0])
p=Image.open('PIE_CORREA_A2_EMPALME_CAPA.png').convert('RGBA')
study=base.copy(); study.paste(p,(922,281),p)
B=np.asarray(study)
# 365 is separate and preserved, so comparisons are on the current study.
patch=Image.open('PIE_CORREA_C_RAIZ_CAPA.png').convert('RGBA')
study.paste(patch,(1095,188),patch)
B=np.array(study); A=B
"""Resample A across the entire visible span, leaving the toe row, sole and other straps untouched."""
# Move the span and connect with a material face that terminates behind the foot, not a drawn line.
from scipy.ndimage import map_coordinates, gaussian_filter
A=np.array(study);rng=np.random.default_rng(376)
fs=gaussian_filter(rng.normal(size=A.shape[:2]),(.55,1.9));fs/=fs.std()
def cb(xs,v,z):return PchipInterpolator(xs,v)(np.clip(z,xs[0],xs[-1]))
xs=[914,919,924,933,946,960,980,997,1013,1030,1047,1060]
hi=cb(xs,[341,336,328,316,307,299,290,286,284,281.5,280,280],X)
lo=cb(xs,[342,336.5,332,323,314,307,301,298,296.5,298,305,314],X)
horizon=cb([326,330,334,338,342],[929,922.5,918,913,908],Y)
w=cb(xs,[0,0,.4,1.2,3.8,6.6,9.1,10.5,8,4.4,1,0],X)
yzone=(Y>=273)&(Y<=348)&(X>=909)&(X<=1060)
out=[('Referencia anclada',r2),('312 · control de A',study)]
for n,name,depth,skew,occlude in [
 (376,'inclina el vano entre apoyos',1.0,.37,0),
 (377,'vano ancho sin bulto cercano',1.35,.17,0),
 (378,'oculta en el perfil lejano',1.0,.37,.85),
 (379,'separa cara y borde lejano',1.13,.34,1.0),
]:
    a=hi+skew*w;b=lo+depth*w
    sy=np.where(Y<a,Y+(hi-a)*smooth((Y-(a-6))/6),np.where(Y>b,Y+(lo-b)*smooth(((b+8)-Y)/8),hi+(Y-a)*(lo-hi)/np.maximum(.3,b-a)))
    sy=np.where(yzone,sy,Y)
    P=np.stack([map_coordinates(A[...,j].astype(float),[sy,X],order=1,mode='nearest') for j in range(3)],axis=-1)
    if occlude:
        # Project a narrow piece of leather across the seam, then cover it with the foot's near side.
        top=cb([911,918,924,931,940,952],[345,334,326,318,313,308],X)
        bot=cb([911,918,924,931,940,952],[346,342,334,328,320,312],X)
        interior=smooth((Y-top)/1.15)*smooth((bot-Y)/1.5)
        inside=smooth((horizon-X+1.55)/1.65)
        # Match the junction while retaining a slight visible thickness farther up the ramp.
        beyond=smooth((333-Y)/4.3)
        mask=yzone*interior*np.maximum(inside,beyond*.85)*smooth((955-X)/14)*occlude
        t=np.clip((Y-top)/np.maximum(1,bot-top),0,1)
        z=146-32*t+fs*(3.0 if n==379 else 1.5)
        if n==379:z+=8*np.exp(-.5*((t-.16)/.23)**2)
        col=np.stack([z+7,z+3,z-3],axis=-1)
        P=P*(1-mask[...,None])+col*mask[...,None]
    F=np.uint8(np.clip(np.rint(P),0,255))
    assert np.array_equal(A[~yzone],F[~yzone])
    yy,xx=np.where(np.any(F!=A,axis=-1));print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    out.append((f'{n} · {name}',Image.fromarray(F)))
panel=Image.new('RGB',(960,790),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%3*320+7,i//3*395+4
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(r2,m,.5)]):
        panel.paste(q.crop((905,275,1115,411)).resize((162,106)),(x+69,y+20+j*107))
    foot=aligned if i==0 else m
    panel.paste(foot.crop((876,175,1310,434)).resize((180,106)),(x+60,y+240))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+109,y+351))
panel.save('PIE_CORREA_A_DOS_ASIENTOS_COTEJO.jpg',quality=82,optimize=True)
