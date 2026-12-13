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
from scipy.ndimage import map_coordinates
xs=[918,922,926,931,936,942,950,960,973]
def c(vals):return PchipInterpolator(xs,vals)(np.clip(X,xs[0],xs[-1]))
hi=c([334,329,322,315,309,304,299,294,290])
lo=c([335,331,326,321,317,313,308,303,297])
env=smooth((X-919)/4)*smooth((969-X)/24)
zone=(X>=919)&(X<=969)&(Y>=291)&(Y<=343)
rng=np.random.default_rng(366); grain=rng.normal(size=X.shape)
cols=[('Original · encaje local',r2),('312 · control de A',study)]
for n,name,h,l,contact in [
 (366,'gira al bajar las dos aristas',1.8,3.8,0),
 (367,'canto interno más corto',1.3,1.9,0),
 (368,'punto de contacto único',0,1.6,16),
 (369,'vuelta y contacto corto',1.2,3.0,12)]:
    w=env*zone
    a=hi+h*w;b=lo+l*w
    sy=np.where(Y<a,Y+(hi-a)*smooth((Y-(a-6))/6),np.where(Y>b,Y+(lo-b)*smooth(((b+5)-Y)/5),hi+(Y-a)*(lo-hi)/np.maximum(.3,b-a)))
    sy=np.where(zone,sy,Y)
    P=np.stack([map_coordinates(A[...,j].astype(float),[sy,X],order=1,mode='nearest') for j in range(3)],axis=-1)
    # Accompany the actual turn, not the absent hidden continuation.
    k=zone*np.exp(-.5*((X-928)/6.7)**2)*smooth((X-919)/4)*np.exp(-.5*((Y-b-.9)/1.44)**2)
    arr=np.uint8(np.clip(np.rint(P-contact*k[...,None]*(1+.045*grain[...,None])),0,255))
    assert np.array_equal(A[~zone],arr[~zone])
    dy,dx=np.where(np.any(arr!=A,axis=-1));print(n,len(dx),(dx.min(),dy.min(),dx.max(),dy.max()))
    cols.append((f'{n} · {name}',Image.fromarray(arr)))
panel=Image.new('RGB',(960,790),'#f4ede3')
d=ImageDraw.Draw(panel);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(cols):
    x,y=i%3*320+7,i//3*395+4
    d.text((x,y),label,font=f,fill='#38291f')
    for j,q in enumerate([m,Image.blend(r2,m,.5)]):
        panel.paste(q.crop((902,292,985,344)).resize((220,114)),(x+41,y+20+j*115))
    foot=aligned if i==0 else m
    panel.paste(foot.crop((876,175,1310,434)).resize((180,106)),(x+60,y+248))
    q=(r if i==0 else m).copy();q.thumbnail((86,41));panel.paste(q,(x+109,y+354))
panel.save('PIE_CORREA_A2_GIRO_CONTINUO_COTEJO.jpg',quality=78,optimize=True)
