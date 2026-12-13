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
# Move only the face and its alpha, leaving the skin/ground underpainting fixed.
from scipy.ndimage import map_coordinates
t=np.clip((Y-top)/np.maximum(.3,bot-top),0,1)
alpha=smooth((Y-top+.2)/1.25)*smooth((bot-Y+.2)/1.32)*fade*zone
pigment=sample(997+(X-934)*.16,284+11*t)
pigment+=(10*np.exp(-.5*((t-.24)/.16)**2)-20*t**1.65+2.3*tex)[...,None]
K=np.uint8(np.clip(np.rint(under*(1-alpha[...,None])+pigment*alpha[...,None]),0,255))
out=[('Referencia anclada',r2),('384 · control',Image.fromarray(K))]
bounds=(X>=913)&(X<=946)&(Y>=302)&(Y<=348)
for n,name,dx,dy,k,edge in [
 (390,'traslado extremo de 4 × 4',4,-4,0,0),
 (391,'traslado extremo de 8 × 8',8,-8,0,0),
 (392,'traslado y final oculto',7,-7,1,0),
 (393,'traslado con sombra de contacto',7,-7,1,1)]:
    shift=smooth((949-X)/22)*smooth((Y-303)/10)*bounds
    vx=X-dx*shift;vy=Y-dy*shift
    ar=map_coordinates(alpha,[vy,vx],order=1,mode='nearest')
    source=np.stack([map_coordinates(pigment[...,j],[vy,vx],order=1,mode='nearest') for j in range(3)],axis=-1)
    if k:
        # Keep the new end inside the far-side silhouette, not painted across the toe.
        occ=smooth((Y-(334.6-.61*(X-926)))/2.3)*smooth((934-X)/5)*bounds
        ar*=1-occ
    C=under*(1-ar[...,None])+source*ar[...,None]
    if edge:
        contact=bounds*np.exp(-.5*((X-928)/4.3)**2-.5*((Y-(332.3-.76*(X-928)))/1.34)**2)
        C-=14*contact[...,None]
    F=np.uint8(np.clip(np.rint(C),0,255))
    assert np.array_equal(K[~bounds],F[~bounds])
    yy,xx=np.where(np.any(F!=K,axis=-1));print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    out.append((f'{n} · {name}',Image.fromarray(F)))
# 392 fixes the strap as a test control; rebuild just the unusually pale skin.
origin=out[-2][1];Q=np.array(origin);K=Q.astype(float)
sc=(.299*K[...,0]+.587*K[...,1]+.114*K[...,2])
axis=c([913,918,923,928,934,944],[341,336.8,334.1,331.1,326.1,320],X)
seam=(Y-axis)/1.25
mask=(X>=911)&(X<=946)&(Y>=317)&(Y<=348)
broad=np.exp(-.5*((X-923)/8.5)**2-.5*((seam-2.7)/3.45)**2)
narrow=np.exp(-.5*((X-927)/7.6)**2-.5*((seam-.8)/1.5)**2)
light=smooth((sc-165)/48)
skin2=sample(X+7,Y+3.1)
result=[('Referencia anclada',r2),('392 · control',origin)]
for n,name,a,b,w in [(394,'atenúa sólo el borde pálido',.9,0,0),(395,'devuelve valores al flanco',.18,.85,.67),(396,'contacto de piel sin ribete',.55,.91,.93)]:
    blend=mask*light*(broad*b)*w
    F0=K*(1-blend[...,None])+skin2*blend[...,None]
    F0-= (mask*light*(a*27*narrow+b*12*broad))[...,None]
    F=np.uint8(np.clip(np.rint(F0),0,255));assert np.array_equal(Q[~mask],F[~mask])
    yy,xx=np.where(np.any(F!=Q,axis=-1));print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()))
    result.append((f'{n} · {name}',Image.fromarray(F)))
panel=Image.new('RGB',(960,790),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(result):
    x,y=i%3*320+7,i//3*395+4
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(r2,m,.5)]):
        panel.paste(q.crop((905,302,965,355)).resize((148,106)),(x+75,y+20+j*107))
    fview=aligned if i==0 else m
    panel.paste(fview.crop((876,175,1310,434)).resize((180,106)),(x+60,y+240))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+109,y+351))
panel.save('PIE_CORREA_A_FLANCO_COTEJO.jpg',quality=82,optimize=True)
