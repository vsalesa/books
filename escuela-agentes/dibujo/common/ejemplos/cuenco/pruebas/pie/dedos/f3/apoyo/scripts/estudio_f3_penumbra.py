"""Non-destructive F2/F3 study; reproduce from the pie-correas preparation."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
# Receiver-only corrections; anchor each shadow to F3 rather than to the sole rim.
from scipy.interpolate import PchipInterpolator
xs=[940,945,950,956,962,967,973]
edge=PchipInterpolator(xs,[382,383,385,387,388,388,387])(np.clip(X,940,973))
u=Y-edge
gate=(X>942)&(X<972)&(u>=0)&(u<19)&(Y<408)
t=smooth((X-942)/6)*smooth((972-X)/9)*smooth((408-Y)/4)*gate
# No change to toe itself: soften onto the receiver then let the penumbra widen.
core=-13*np.exp(-.5*((u-2.0)/1.45)**2)*np.exp(-.5*((X-954)/5.5)**2)
pen=-11*np.exp(-.5*((u-5.0)/3.35)**2)*np.exp(-.5*((X-954+.23*u)/(5.1+.24*np.maximum(u,0)))**2)
split=-13*np.exp(-.5*((u-2.85)/2.3)**2)*(np.exp(-.5*((X-950)/3.75)**2)+.55*np.exp(-.5*((X-961)/4.3)**2))
roll=3.0*np.exp(-.5*((u-11)/4.2)**2)*np.exp(-.5*((X-954)/9)**2)
t=t*smooth((u+.3)/1.3)*smooth((19-u)/5)
rows=[('Original',aligned),('452 · Control',Image.fromarray(B))]
for name,v in [('548 · Contacto corto',core),('549 · Penumbra creciente',.64*core+pen),('550 · Apoyo asimétrico',split+.62*pen+roll)]:
 z=np.uint8(np.clip(np.rint(B.astype(float)+(v*t)[...,None]),0,255))
 assert np.array_equal(z[~gate],B[~gate]) and np.any(z!=B)
 print(name,int(np.count_nonzero(np.any(z!=B,axis=-1))))
 rows.append((name,Image.fromarray(z)))
full=(876,175,1310,434);box=(927,350,991,421)
p=Image.new('RGB',(960,888),'#f4ede3')
d=ImageDraw.Draw(p);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(rows):
 x=9+i%3*320;y=9+i//3*440
 d.text((x,y),label,font=font,fill='#38291f')
 for j,k in enumerate([m,Image.blend(aligned,m,.5)]):
  p.paste(k.crop(box).resize((161,138)),(x+64,y+20+j*140))
 p.paste(m.crop(full).resize((214,128)),(x,y+300))
 sc=(r if i==0 else m).copy();sc.thumbnail((91,46));p.paste(sc,(x+218,y+370))
p.save('PIE_F3_PENUMBRA_COTEJO.jpg',quality=84,optimize=True)
