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
from scipy.ndimage import map_coordinates,gaussian_filter
xs=[915,922,930,940,952,966,982,998,1014,1027,1038,1048,1057]
def curve(v):return PchipInterpolator(xs,v)(np.clip(X,xs[0],xs[-1]))
hi=curve([338,325,314,307,300,294,289.5,286,284,282,281.5,281,280])
lo=curve([338.5,330,322,315,309,303.5,300,297.5,296.5,297.5,300,305,311])
roi=(X>=915)&(X<=1057)&(Y>=278)&(Y<=345)
tail=smooth((1057-X)/24)
wide=curve([0,.6,1.3,2.4,4.2,6,6.8,7.3,6.3,4.1,1.9,.45,0])
rng=np.random.default_rng(370); f=gaussian_filter(rng.normal(size=A.shape[:2]),(.5,1.6));f/=f.std()
out=[('Referencia anclada',r2),('312 · control de A',study)]
for n,name,h,l,j,tones in [
    (370,'ancho repartido de borde a borde',.28,.72,0,0),
    (371,'crece hacia el empeine',0,1.0,0,0),
    (372,'cierra primero en el lado lejano',.25,.84,3.8,0),
    (373,'une el arco al tramo de la suela',.3,.82,1.0,0),
    (374,'distingue cara y canto interior',.23,.85,3.8,1),
    (375,'conserva un solo borde en el giro',.28,.77,4.3,2),
]:
    join=j*np.exp(-.5*((X-924)/8.6)**2)
    a=hi+tail*(-h*wide+.68*join);b=lo+tail*(l*wide+join)
    if n==373:b+=tail*3.1*np.exp(-.5*((X-1036)/11)**2)
    # Continuous inverse remap across the old rim and underlying skin, not an added piece.
    sy=np.where(Y<a,Y+(hi-a)*smooth((Y-(a-6))/6),np.where(Y>b,Y+(lo-b)*smooth(((b+8)-Y)/8),hi+(Y-a)*(lo-hi)/np.maximum(.3,b-a)))
    sy=np.where(roi,sy,Y)
    P=np.stack([map_coordinates(A[...,k].astype(float),[sy,X],order=1,mode='nearest') for k in range(3)],axis=-1)
    if tones:
        # Keep the new outline fixed; one darker inner plane and a very short heel-side occlusion.
        w=smooth((Y-a)/2)*smooth((b-Y+.1)/1.2)*tail*roi
        u=np.clip((Y-a)/np.maximum(.1,b-a),0,1)
        core=12*u**1.5 if tones==1 else 19*u**1.9
        lift=(4 if tones==1 else 7)*np.exp(-.5*((u-.21)/.15)**2)
        contact=roi*5.4*np.exp(-.5*((X-926)/9)**2- .5*((Y-b-.7)/1.12)**2)*smooth((X-919)/4)
        P+=(w*(-core+lift+1.6*f)-contact)[...,None]
    F=np.uint8(np.clip(np.rint(P),0,255))
    assert np.array_equal(A[~roi],F[~roi])
    yy,xx=np.where(np.any(F!=A,axis=-1));print(n,len(xx),(xx.min(),yy.min(),xx.max(),yy.max()),[round(float(b[320,i]-a[320,i]),1) for i in [935,970,1008]])
    out.append((f'{n} · {name}',Image.fromarray(F)))
panel=Image.new('RGB',(1280,790),'#f4ede3')
d=ImageDraw.Draw(panel);fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(out):
    x,y=i%4*320+7,i//4*395+4
    d.text((x,y),label,font=fnt,fill='#38291f')
    for j,q in enumerate([m,Image.blend(r2,m,.5)]):
        panel.paste(q.crop((905,275,1115,411)).resize((162,106)),(x+69,y+20+j*107))
    foot=aligned if i==0 else m
    panel.paste(foot.crop((876,175,1310,434)).resize((180,106)),(x+60,y+240))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+109,y+351))
panel.save('PIE_CORREA_A_EXTREMO_A_EXTREMO_COTEJO.jpg',quality=82,optimize=True)
