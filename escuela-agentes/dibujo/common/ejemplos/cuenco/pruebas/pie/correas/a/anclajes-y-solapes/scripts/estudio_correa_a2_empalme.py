"""Generate disposable candidates against study 247. Original used only to compare."""
from pathlib import Path
src=Path(__file__).with_name('estudio_correa_boceto_dos_aristas.py')
exec(src.read_text().split('# Sketch exposed edges')[0])
from scipy.ndimage import map_coordinates
def curve(x,y):
    return PchipInterpolator(x,y)(np.clip(X,x[0],x[-1]))
xv=[922,930,940,952,966,982,1000,1018,1032]
upper=curve(xv,[331,318,308,300,294,289,285,282,281])
rng=np.random.default_rng(311)
grain=np.clip(rng.normal(0,1.9,A.shape[:2]),-4,4)
ims=[('Original: registro local',r2),('Control: estudio 247',base)]
patches={}
for n,label,lower,restore,contact in [
 (311,'Empalme sin remate',[332,325,318,311,305,301,299,299,301],1,0),
 (312,'Empalme y contacto tenue',[332,325,318,311,305,301,299,299,301],1,.42),
 (313,'Cara inferior irregular',[332,326,319,311,305,300,297,298,301],1,.61),
 (314,'Contacto corto sin ribete',[332,325,318,311,305,301,299,299,301],2,.56),
]:
    a=[948,956,964,976,986,997,1008,1020]
    bot=curve(a,[333,334,330,325,320,315,312,312])
    hi=curve(a,[316,310,305,300,297,294,294,294])
    lay=smooth((Y-hi)/3)*smooth((bot-Y)/6)*smooth((X-948)/5)*smooth((1020-X)/11)
    # Estimate the newly exposed instep from nearby study skin in two directions.
    xx=X+(6 if restore==1 else 11)
    yy=np.maximum(Y+16,bot+3)
    sample=np.stack([map_coordinates(gaussian_filter(A[...,ch].astype(float),1.2),[yy,xx],order=1,mode='nearest') for ch in range(3)],axis=-1)
    sample2=np.stack([map_coordinates(gaussian_filter(A[...,ch].astype(float),2.2),[Y+19,X-10],order=1,mode='nearest') for ch in range(3)],axis=-1)
    sample=.73*sample+.27*sample2-3+grain[...,None]*.6
    pix=A*(1-lay[...,None])+sample*lay[...,None]
    low=curve(xv,lower)
    d=np.clip((Y-upper)/np.maximum(.5,low-upper),0,1)
    fill=138-33*d+grain+3*np.sin(X*.25)
    cover=smooth((Y-upper+.4)/1.8)*smooth((low-Y+.5)/1.75)*smooth((X-922)/4)*smooth((1032-X)/21)
    pix=pix*(1-cover[...,None])+np.stack([fill+7,fill+3,fill-4],axis=-1)*cover[...,None]
    a=[961,967,981,991,1005,1018,1026]
    line=curve(a,[325,322,315,310,303,296,293])
    branch=np.exp(-.5*((Y-line)/(1.02 if n!=314 else .86))**2)*smooth((X-(961 if n!=314 else 973))/7)*smooth((1026-X)/8)*(1-cover)
    branch*=np.abs(Y-line)<3
    pix=pix-branch[...,None]*59*contact
    arr=np.uint8(np.clip(np.rint(pix),0,255)); diff=(arr!=A).any(axis=-1)
    y,x=np.nonzero(diff)
    print(n,len(x),(x.min(),y.min(),x.max(),y.max()))
    assert x.min()>=922 and x.max()<=1032 and y.min()>=279 and y.max()<=334
    ims.append((f'{n} · {label}',Image.fromarray(arr)))
    patches[n]=(arr,diff)
w=275
panel=Image.new('RGB',(3*w,798),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,im) in enumerate(ims):
    x,y=i%3*w+8,i//3*399+5
    d.text((x,y),label,font=font,fill='#38291f')
    for j,item in enumerate((im,Image.blend(r2,im,.5))):
        panel.paste(item.crop((909,274,1040,344)).resize((258,137),Image.Resampling.LANCZOS),(x,y+22+j*138))
    panel.paste(im.crop((874,276,1134,416)).resize((185,99),Image.Resampling.LANCZOS),(x+34,y+296))
study=ims[3][1]  # 312: best continuous silhouette, not a finished rendering.
arr,diff=patches[312]
roi=(922,281,1033,335)
rgba=np.dstack((arr,diff.astype(np.uint8)*255))
imlayer=Image.fromarray(rgba).crop(roi)
imlayer.save('PIE_CORREA_A2_EMPALME_CAPA.png')
rebuild=base.copy()
rebuild.paste(imlayer,roi[:2],imlayer)
assert np.array_equal(np.asarray(rebuild),arr)
ext=Image.new('RGB',(3*w,963),'#f4ede3')
ext.paste(panel,(0,0))
d=ImageDraw.Draw(ext)
for i,(label,im) in enumerate([('Original sin registro local',r),('Control 247',base),('312 en la escena',study)]):
    x=i*w+8
    d.text((x,803),label,font=font,fill='#38291f')
    im=im.copy()
    im.thumbnail((258,137),Image.Resampling.LANCZOS)
    ext.paste(im,(x,823))
ext.save('PIE_CORREA_A2_EMPALME_COTEJO.jpg',quality=78,optimize=True)
