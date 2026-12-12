"""Generate study variants only. Run beside estudio_correa_boceto_dos_aristas.py with the same three input arguments."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Sketch exposed edges')[0])
def ink(xs,ups,downs,fade,dark):
    xx=np.clip(X,xs[0],xs[-1])
    top=PchipInterpolator(xs,ups)(xx)
    bot=PchipInterpolator(xs,downs)(xx)
    mask=smooth((Y-top+.25)/1.35)*smooth((bot-Y+.25)/1.35)
    mask*=smooth((X-xs[0])/3.2)*smooth((xs[-1]-X)/fade)
    rng=np.random.default_rng(306)
    setone=np.clip((Y-top)/np.maximum(.3,bot-top),0,1)
    tone=dark+12*(1-setone)+rng.normal(0,2,A.shape[:2])
    return mask,np.stack([tone+8,tone+3,tone-4],axis=2)
xs=[922,930,940,952,966,982,1000,1016]
configs=[
(306,'Guía 304 literal',[329,316,304,298,291,286,281,280],[329,323,314,307,299,294,290,285],17,113),
(307,'Vuelta ajustada al empalme',[331,319,308,300,293,289,285,282],[332,325,318,311,305,303,303,303],37,114),
(308,'Vuelta corta con hueco',[332,320,312,302,295,291,288,285],[333,327,320,312,306,301,298,297],42,103),
(309,'Vuelta + entrante aislado',[331,319,308,300,293,289,285,282],[332,325,318,311,305,303,303,303],37,114),
(310,'Retirar el remate duplicado',[331,319,308,300,293,289,285,282],[332,325,318,311,305,303,303,303],37,114)]
ims=[('Original (registro local)',r2),('Control 247',base)]
for n,name,t,b,f,k in configs:
    mask,colors=ink(xs,t,b,f,k)
    pix=A*(1-mask[...,None])+colors*mask[...,None]
    if n==310:
        a=[953,958,966,976,986,997]
        xx=np.clip(X,a[0],a[-1])
        hi=PchipInterpolator(a,[324,316,308,303,299,296])(xx)
        lo=PchipInterpolator(a,[325,326,323,316,310,305])(xx)
        lay=smooth((Y-hi)/2)*smooth((lo-Y)/1.4)*smooth((X-953)/3)*smooth((997-X)/10)*(1-mask)
        # Reconstruct the uncovered local area from the study itself, not the reference.
        ys=np.minimum(Y+13,A.shape[0]-1)
        fill=gaussian_filter(A.astype(float),(1.6,1.3,0))[ys,X]
        pix=pix*(1-lay[...,None])+fill*lay[...,None]
    if n in (309,310):
        m,c=ink([964,972,984,995,1007,1018,1026],[323,319,314,307,300,293,290],[324,322,317,309,303,296,291],6,127)
        pix=pix*(1-.83*m[...,None])+.83*c*m[...,None]
    cand=np.rint(np.clip(pix,0,255)).astype('uint8')
    y,x=np.nonzero(np.any(cand!=A,axis=-1))
    assert 920<=x.min() and x.max()<=1026 and y.min()>=279 and y.max()<=335
    print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    ims.append((f'{n} · {name}',Image.fromarray(cand)))
w=278
canvas=Image.new('RGB',(4*w,800),'#f4ede3')
d=ImageDraw.Draw(canvas);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,im) in enumerate(ims):
    x,y=i%4*w+8,i//4*400+5
    d.text((x,y),label,font=font,fill='#38291f')
    box=(908,274,1040,344); full=(874,276,1134,416)
    for j,item in enumerate((im,Image.blend(r2,im,.5))):
        canvas.paste(item.crop(box).resize((260,137),Image.Resampling.LANCZOS),(x,y+22+j*138))
    canvas.paste(im.crop(full).resize((205,99),Image.Resampling.LANCZOS),(x+25,y+300))
canvas.save('PIE_CORREA_A2_TRASLADO_COTEJO.jpg',quality=78,optimize=True)
