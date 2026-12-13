"""Test the visible far-side return of study 312, without reconstructing the hidden strap."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Sketch exposed edges')[0])
p=Image.open('PIE_CORREA_A2_EMPALME_CAPA.png').convert('RGBA')
study=base.copy(); study.paste(p,(922,281),p)
B=np.asarray(study)
xx=[922,926,931,937,943,951,962,974]
groups=[
 (318,'Descenso corto de canto',[335,328,321,312,307,302,296,292],[335,332,328,321,317,312,305,299],126),
 (319,'Ocultación oblicua bajo piel',[335,326,318,312,307,302,297,292],[335,332,328,322,318,312,305,299],115),
 (320,'Cara estrecha, con sombra',[335,329,322,316,309,303,297,292],[335,332,329,324,319,313,306,299],139),
]
cols=[('Original · encaje local',r2),('Control · 312',study)]
for n,name,top,bot,val in groups:
    x=np.clip(X,xx[0],xx[-1])
    hi=PchipInterpolator(xx,top)(x);lo=PchipInterpolator(xx,bot)(x)
    depth=smooth((Y-hi+.22)/1.35)*smooth((lo-Y+.32)/1.35)
    occluder=PchipInterpolator(xx,[335,332,328,323,319,313,307,301])(x)
    fade=smooth((X-922)/2)*smooth((974-X)/19)*smooth((occluder-Y+.6)/1.7)
    if n==320:
        fade*=.9
        # A narrow broken contact shadow, distinct from the main face.
        depth=np.maximum(depth,.51*np.exp(-.5*((Y-lo+0.5)/.7)**2)*smooth((X-929)/3)*smooth((966-X)/10))
    mask=depth*fade
    yfrac=np.clip((Y-hi)/np.maximum(.3,lo-hi),0,1)
    rng=np.random.default_rng(315)
    z=val-39*yfrac+rng.normal(0,2,A.shape[:2])
    c=np.stack([z+8,z+3,z-3],axis=-1)
    out=np.asarray(np.rint(B*(1-mask[...,None])+c*mask[...,None]),dtype=np.uint8)
    m=np.any(out!=B,axis=-1); y,x=np.nonzero(m)
    print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    assert 910<=x.min()<=x.max()<=974 and 291<=y.min()<=y.max()<=336
    cols.append((f'{n} · {name}',Image.fromarray(out)))
w=254; panel=Image.new('RGB',(5*w,686),'#f4ede3')
d=ImageDraw.Draw(panel); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(name,im) in enumerate(cols):
    x=i*w+7
    d.text((x,4),name,font=f,fill='#38291f')
    for j,item in enumerate((im,Image.blend(r2,im,.5))):
        panel.paste(item.crop((900,298,970,351)).resize((239,180),Image.Resampling.LANCZOS),(x,24+j*181))
    panel.paste(im.crop((875,273,1135,419)).resize((239,134),Image.Resampling.LANCZOS),(x,388))
    scene=(r if i==0 else im).copy()
    scene.thumbnail((239,118),Image.Resampling.LANCZOS);panel.paste(scene,(x,546))
panel.save('PIE_CORREA_A2_OCLUSION_COTEJO.jpg',quality=78,optimize=True)
