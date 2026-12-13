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
# Repaint the visible continuous face as a new shape, preserving the existing near-side drop.
from scipy.ndimage import map_coordinates, gaussian_filter
A=np.array(study);rng=np.random.default_rng(380)
def c(xs,vs,axis):return PchipInterpolator(xs,vs)(np.clip(axis,xs[0],xs[-1]))
xs=[914,919,925,934,946,961,978,994,1010,1025,1039,1057]
high=c(xs,[344,337,325,313,303,295,289,285,282.7,281.8,281,280],X)
low=c(xs,[345,340,333,325,317,311,306,303.5,301.7,303.7,306,315],X)
axis=c([326,330,334,338,343],[929,922,917.5,911.5,903],Y)
end=smooth((1057-X)/24)
patch=(X>=913)&(X<=1057)&(Y>=278)&(Y<=345)
fx=gaussian_filter(rng.normal(size=A.shape[:2]),(.6,2.1));fx/=fx.std()
fn=gaussian_filter(rng.normal(size=A.shape[:2]),(.85,5.3));fn/=fn.std()
out=[('Referencia anclada',r2),('312 · control de A',study)]
for n,name,a,b,occ,face in [
    (380,'cara continua, apoyo bajo',0,1.9,0,0),
    (381,'vuelta estrecha y oculta',.9,-1.8,1,1),
    (382,'vuelta ancha con luz corta',-.6,1.7,1,2),
    (383,'franja menos alta y más oblicua',1.8,0,1,3),
]:
    top=high+a*end
    bot=low+b*end
    if n==383:bot+=np.exp(-.5*((X-954)/19)**2)*2.1
    t=np.clip((Y-top)/np.maximum(.3,bot-top),0,1)
    taper=smooth((X-914)/4.3)*end
    alpha=smooth((Y-top+.25)/1.07)*smooth((bot-Y+.3)/1.3)*taper*patch
    if occ:
        # The toe partly masks the underside in just the last 10 px; no dark trace over its contour.
        hide=smooth((X-axis+.3)/1.2)*smooth((Y-330)/3)*smooth((930-X)/6)
        alpha*=1-hide
    samplex=996+(X-934)*.18
    sampley=284+11*t
    stock=np.stack([map_coordinates(A[...,k].astype(float),[sampley,samplex],order=1,mode='nearest') for k in range(3)],axis=-1)
    roll=(6+face*2)*np.exp(-.5*((t-.24)/.16)**2)-(9+face*4)*t**1.8
    noise=(1.1+face*.38)*fx+1.6*fn
    stock+=(roll+noise)[...,None]
    F=np.uint8(np.clip(np.rint(A*(1-alpha[...,None])+stock*alpha[...,None]),0,255))
    assert np.array_equal(A[~patch],F[~patch])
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
panel.save('PIE_CORREA_A_CARA_RETORNO_COTEJO.jpg',quality=82,optimize=True)
