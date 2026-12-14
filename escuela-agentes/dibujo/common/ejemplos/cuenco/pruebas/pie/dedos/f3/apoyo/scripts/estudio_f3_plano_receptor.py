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
# Lift only the receiving plane, separating contact islands without painting the toes.
gate=(X>944)&(X<986)&(u>=3)&(Y<411)
t=smooth((X-944)/6)*smooth((986-X)/7)*smooth((u-3)/3)*smooth((411-Y)/6)*gate
# A broken wedge of ambient light, tilted along the receiving surface.
slope=X-970+.39*(u-9)
wedge=np.exp(-.5*((u-8.8)/4.3)**2)*np.exp(-.5*(slope/(4.7+.17*np.maximum(u,0)))**2)
wing=np.exp(-.5*((u-11)/4.0)**2)*np.exp(-.5*((X-954+.27*u)/10.0)**2)
restore=-6*np.exp(-.5*((u-5)/2.3)**2)*np.exp(-.5*((X-954)/5.5)**2)
rows=[('Original',aligned),('452 · Control',Image.fromarray(B))]
for name,v in [('551 · Rebote entre apoyos',15*wedge),('552 · Plano oblicuo',15*wedge+9*wing),('553 · Plano con contacto',19*wedge+7*wing+restore)]:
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
p.save('PIE_F3_PLANO_RECEPTOR_COTEJO.jpg',quality=84,optimize=True)
