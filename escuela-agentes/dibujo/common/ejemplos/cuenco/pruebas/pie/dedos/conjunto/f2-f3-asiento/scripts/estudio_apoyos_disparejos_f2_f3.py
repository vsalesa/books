"""Non-destructive F2/F3 study; reproduce from the pie-correas preparation."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
gate=(X>923)&(X<986)&(Y>373)&(Y<410)
env=gate*smooth((X-923)/5)*smooth((986-X)/7)*smooth((Y-373)/7)*smooth((410-Y)/5)
# Independent contact roots: a broad shallow near F2 root, and a short, angled F3 root.
# No sampled pixels are changed via reference transfer; original is diagnostic only.
e2=395.2+.22*(X-944)+.022*(X-944)**2
e3=402.8+.28*(X-969)+.018*(X-969)**2
u2=Y-e2;u3=Y-e3
f2=np.exp(-.5*((X-943)/7.0)**2);f3=np.exp(-.5*((X-972)/6.7)**2)
turn2=(4.8*np.exp(-.5*((u2+9.6)/4.3)**2)-5.8*np.exp(-.5*((u2+3.4)/2.9)**2))*f2
turn3=(4.3*np.exp(-.5*((u3+8.1)/3.2)**2)-3.4*np.exp(-.5*((u3+3.2)/2.0)**2))*f3
receiver=(6*g(936,403,13,5,.25)+5*g(970,407,10,3.8,.18))
roots=-9.2*np.exp(-.5*((u2-.55)/1.50)**2)*f2 -7.3*np.exp(-.5*((u3-.65)/1.1)**2)*f3
rows=[('Original',aligned),('452 · Control',Image.fromarray(B))]
for name,v in [('482 · Raíces asimétricas',receiver+roots),('483 · Caídas independientes',turn2+turn3),('484 · Apoyo y caída',.8*receiver+roots+turn2+turn3)]:
 z=np.uint8(np.clip(np.rint(B.astype(float)+(v*env)[...,None]),0,255))
 assert np.array_equal(z[~gate],B[~gate]) and np.any(z!=B)
 rows.append((name,Image.fromarray(z)))
full=(876,175,1310,434);box=(904,342,994,419)
p=Image.new('RGB',(960,888),'#f4ede3')
d=ImageDraw.Draw(p);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(rows):
 x=9+i%3*320;y=9+i//3*440
 d.text((x,y),label,font=font,fill='#38291f')
 for j,k in enumerate([m,Image.blend(aligned,m,.5)]):
  p.paste(k.crop(box).resize((161,138)),(x+64,y+20+j*140))
 p.paste(m.crop(full).resize((214,128)),(x,y+300))
 sc=(r if i==0 else m).copy();sc.thumbnail((91,46));p.paste(sc,(x+218,y+370))
p.save('PIE_F2_F3_RAICES_COTEJO.jpg',quality=84,optimize=True)
