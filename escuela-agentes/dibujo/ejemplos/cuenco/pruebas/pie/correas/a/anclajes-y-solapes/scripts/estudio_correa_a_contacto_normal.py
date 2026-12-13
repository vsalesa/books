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
# Remove the old face from its footprint before compositing the replacement.
from scipy.ndimage import map_coordinates, gaussian_filter
A=np.array(study);rng=np.random.default_rng(384)
def c(xs,vs,axis):return PchipInterpolator(xs,vs)(np.clip(axis,xs[0],xs[-1]))
xs=[914,920,927,938,950,963,978,994,1010,1025,1040,1057]
oldtop=c(xs,[344,332,319,308,300,294,289.2,285.5,283.5,282,281,281],X)
oldbot=c(xs,[345,334,324,316,310,305,301,298,297,298,301.5,310],X)
horizon=c([914,921,927,938,951,968,990,1008,1025,1040,1057],[338,331.5,326.5,319,311,305,299.8,298,299,303,310],X)
zone=(X>=913)&(X<=1057)&(Y>=276)&(Y<=348)
fade=smooth((1057-X)/24)*smooth((X-913)/4)
remove=smooth((Y-oldtop+3)/2.5)*smooth((oldbot+2-Y)/2.2)*fade*zone
def sample(sx,sy):
    return np.stack([map_coordinates(A[...,k].astype(float),[sy,sx],order=1,mode='nearest') for k in range(3)],axis=-1)
ground=sample(X-1.6,oldtop-4-(oldtop-Y)*.2)
skin=sample(X+1.9,oldbot+5+(Y-oldbot)*.14)
foot=smooth((Y-horizon+.6)/1.8)
replacement=ground*(1-foot[...,None])+skin*foot[...,None]
under=A*(1-remove[...,None])+replacement*remove[...,None]
tex=gaussian_filter(rng.normal(size=A.shape[:2]),(.6,2.4));tex/=tex.std()
out=[('Referencia anclada',r2),('312 · control de A',study),('Base limpia · no cuenta',Image.fromarray(np.uint8(np.clip(np.rint(under),0,255))))]
top=c(xs,[343,335,324,311,301,294,288.6,285,282.7,281.6,281,281],X)
bot=c(xs,[344.5,338,333,325,317,312,306,303.5,301.4,303.2,306.2,314],X)
for n,name,e,f,oc in [(384,'arco completo sobre base limpia',0,0,0),(385,'retorno en el flanco lejano',1,-.8,1),(386,'cara más ancha sobre el pie',.3,1.9,1)]:
    a=top+e*fade;b=bot+f*fade
    t=np.clip((Y-a)/np.maximum(.3,b-a),0,1)
    alpha=smooth((Y-a+.2)/1.25)*smooth((b-Y+.2)/1.32)*fade*zone
    if oc:
        hide=smooth((Y-horizon+.1)/1.6)*smooth((931-X)/5)
        alpha*=1-hide
    pigment=sample(997+(X-934)*.16,284+11*t)
    pigment+=(10*np.exp(-.5*((t-.24)/.16)**2)-20*t**1.65+2.3*tex)[...,None]
    F=np.uint8(np.clip(np.rint(under*(1-alpha[...,None])+pigment*alpha[...,None]),0,255))
    assert np.array_equal(A[~zone],F[~zone])
    yy,xx=np.where(np.any(F!=A,axis=-1));print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    out.append((f'{n} · {name}',Image.fromarray(F)))
# Measure from the visible face at a normal to the locally marked centerline.
# Marks are independently read off the anchored crops; no pigment is sampled from the reference.
anchor=[923,928,934,941,950,960]
edges={
 'ref':([335,322,315,307,300,297],[335.8,328,322,317,311.5,306]),
 '384':([333,326,318,310,302,298],[337,332,326.5,321,315,309])
}
def section(p,tops,bots):
    h=PchipInterpolator(anchor,tops,extrapolate=True);l=PchipInterpolator(anchor,bots,extrapolate=True)
    y=(h(p)+l(p))/2;s=(h.derivative()(p)+l.derivative()(p))/2
    n=np.array([-s,1.])/np.sqrt(1+s*s)
    from scipy.optimize import brentq
    roots=[brentq(lambda z:y+n[1]*z-k(p+n[0]*z),-18,18) for k in (h,l)]
    return round(roots[1]-roots[0],1)
for key,(h,l) in edges.items():
    print('width',key,[section(x,h,l) for x in (931,939,949)])
src=np.array(out[3][1]); baseline=out[3][1]
theta=c(anchor,[333.6,326.5,318.7,310.5,302.4,298.5],X)
slo=np.gradient(theta,axis=1)
dn=(Y-theta)/np.sqrt(1+slo*slo)
limits=(X>=916)&(X<=961)&(Y>=299)&(Y<=345)
weight=smooth((X-916)/5)*smooth((958-X)/11)*limits
# Remove only the artificial highlight from the old composite; leave real material light.
neighbor=sample(X-1.6,Y-3.8)
P=np.array(src,dtype=float);lum=np.mean(P,axis=-1);near=np.mean(neighbor,axis=-1)
strip=weight*np.exp(-.5*((dn+.78)/.93)**2)*smooth((lum-near-3)/12)
full=[('Referencia anclada',r2),('384 · control',baseline)]
for m,name,q,j,t in [(387,'halo exterior atenuado',.7,0,0),(388,'contacto de la punta',.7,1,1),(389,'une filo y sombra corta',1,.67,.7)]:
    w=strip*q
    painted=P*(1-w[...,None])+neighbor*w[...,None]
    end=limits*np.exp(-.5*((X-923)/4.3)**2-.5*((dn-1.0)/1.46)**2)
    along=limits*np.exp(-.5*((X-931)/8.1)**2-.5*((dn-2.0)/1.5)**2)
    painted+=(-28*j*end-12*t*along)[...,None]
    F=np.uint8(np.clip(np.rint(painted),0,255));assert np.array_equal(src[~limits],F[~limits])
    yy,xx=np.where(np.any(F!=src,axis=-1));print(m,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    full.append((f'{m} · {name}',Image.fromarray(F)))
panel=Image.new('RGB',(960,790),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(full):
    x,y=i%3*320+7,i//3*395+4
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(r2,m,.5)]):
        panel.paste(q.crop((905,302,965,355)).resize((148,106)),(x+75,y+20+j*107))
    footview=aligned if i==0 else m
    panel.paste(footview.crop((876,175,1310,434)).resize((180,106)),(x+60,y+240))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+109,y+351))
panel.save('PIE_CORREA_A_CONTACTO_NORMAL_COTEJO.jpg',quality=82,optimize=True)
