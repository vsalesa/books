"""Isolate pore relief and edge wear from the outline/stitch on the 452 study."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
exec(src.read_text().split(chr(10)+'panel=')[0])
baseline=np.array(panels[3][1])
right=oldright+.88*add
crop=(1030,343,1120,400)
x0,y0,x1,y1=crop
sl=np.s_[y0:y1,x0:x1]
xx,yy=X[sl],Y[sl]
side=(right-X)[sl]
height=(stitch-Y)[sl]
inside=smooth((X-left-1)[sl]/6)*smooth((Y[sl]-343)/9)*smooth((height-2.8)/4)
zone=(side>1.3)&(height>2.8)&(X[sl]>left[sl]+1)
inside*=smooth((side-1.3)/3.7)*zone
rng=np.random.default_rng(451237)
pores=np.zeros_like(xx,dtype=float)
for _ in range(220):
    x,y=rng.uniform(x0,x1),rng.uniform(y0,y1)
    w=rng.uniform(.36,1.3)
    h=rng.uniform(.36,1.1)
    st=rng.uniform(.6,1.8)
    d=np.exp(-.5*((xx-x)**2/w**2+(yy-y)**2/h**2))
    r0=np.exp(-.5*((xx-x+.53)**2/w**2+(yy-y+.45)**2/h**2))
    pores+=st*(.7*r0-d)
# Separate short abrasion islands at the flexing exposed outer corner. No long rim.
wear=np.zeros_like(pores)
for y,dist,w,h in [(353,3.8,1,1.3),(361,4,1.2,1.8),(370,5,1.6,2.1),(374,3.4,.85,.85),(381,3.4,1.7,1.3),(385,5.1,1.25,1.2)]:
    dy=yy-y
    wear+=np.exp(-.5*(dy**2/h**2+(side-dist)**2/w**2))
    wear-=.56*np.exp(-.5*((dy-.72)**2/h**2+(side-dist+.88)**2/w**2))
comp=[('Referencia anclada',near_ref),('452 · control',Image.fromarray(baseline))]
for n,label,a,b in [(460,'Poros discontinuos',8,0),(461,'Roce puntual del borde',0,12),(462,'Poro y roce separados',10,10)]:
    sh=inside*(a*pores+b*wear)
    F=baseline.copy()
    F[sl]=np.clip(np.rint(F[sl].astype(float)+sh[...,None]),0,255).astype('uint8')
    assert np.array_equal(F[sl][~zone],baseline[sl][~zone])
    assert np.array_equal(F[Y>=stitch],baseline[Y>=stitch])
    changed=np.any(F!=baseline,axis=-1)
    assert changed.sum()==np.any(F[sl]!=baseline[sl],axis=-1).sum()>0
    print(n,changed.sum(),float(sh.min()),float(sh.max()))
    comp.append((str(n)+' · '+label,Image.fromarray(F)))
panel=Image.new('RGB',(960,860),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(comp):
    x,y=i%3*320+6,i//3*430+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near_ref,m,.5)]):
        panel.paste(q.crop((1024,319,1130,410)).resize((151,130)),(x+85,y+22+j*132))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((210,125)),(x+13,y+291))
    q=(r if i==0 else m).copy();q.thumbnail((86,43));panel.paste(q,(x+224,y+382))
panel.save('PIE_CORREA_A_PORO_ROCE_COTEJO.jpg',quality=84,optimize=True)
