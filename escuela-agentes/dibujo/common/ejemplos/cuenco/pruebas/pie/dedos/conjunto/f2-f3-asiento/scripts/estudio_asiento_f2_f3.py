"""Reproduce the F2/F3 study from the prepared pie-correas workspace."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
gate=(X>920)&(X<985)&(Y>365)&(Y<411)
over=np.where(gate,smooth((X-920)/7)*smooth((985-X)/9)*smooth((Y-365)/9)*smooth((411-Y)/6),0.)
def ribbon(x1,y1,x2,y2,shoulder):
    curve=y1+(y2-y1)*smooth((X-x1)/(x2-x1))
    u=(Y-curve)/shoulder
    return np.exp(-.5*u*u)*smooth((X-x1)/4)*smooth((x2-X)/5)
bed=6.4*g(946,403,13,6,.22)+3.5*g(970,407,13,3,0)
feet=-7.5*ribbon(930,394,951,401,1.55)-4.5*ribbon(954,398,981,407,1.9)
grad=6*g(945,381,9,7,.2)-5*g(946,392,9,4,.27)+4*g(965,390,6,6,.22)-5*g(969,400,9,5,.25)
variants=[('Original',aligned),('452 · Control',Image.fromarray(B))]
for name,v in [('479 · Plano receptor',bed),('480 · Apoyo discontinuo',bed+feet),('481 · Dos curvas de valor',grad)]:
    z=np.uint8(np.clip(np.rint(B.astype(float)+(v*over)[...,None]),0,255))
    assert np.array_equal(z[~gate],B[~gate]) and np.any(z!=B)
    variants.append((name,Image.fromarray(z)))
full=(876,175,1310,434);box=(904,342,994,419)
p=Image.new('RGB',(960,888),'#f4ede3')
d=ImageDraw.Draw(p);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(variants):
    x=9+i%3*320;y=9+i//3*440
    d.text((x,y),label,font=font,fill='#38291f')
    for j,k in enumerate([m,Image.blend(aligned,m,.5)]):
        p.paste(k.crop(box).resize((161,138)),(x+64,y+20+j*140))
    p.paste(m.crop(full).resize((214,128)),(x,y+300))
    sc=(r if i==0 else m).copy();sc.thumbnail((91,46));p.paste(sc,(x+218,y+370))
p.save('PIE_F2_F3_ASIENTO_COTEJO.jpg',quality=84,optimize=True)
