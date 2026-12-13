"""Study tonal masses of the near A face without changing shape or sewing.

Run from prepared pie-correas workspace:
python /path/to/estudio_correa_a_masas_desgaste.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png
The reference is used only to compare, not as source pixels in the study.
"""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k: v for k, v in ns.items() if not k.startswith('__')})
B = np.asarray(panels[3][1])
right = oldright + .88 * add
u = (X-left)/np.maximum(1,right-left)
gate = (u>.09)&(u<.97)&(Y>321)&(Y<393)&(Y<stitch-3)
mask = gate * smooth((u-.09)/.14)*smooth((.97-u)/.12)*smooth((Y-321)/13)*smooth((stitch-Y-3)/4)
turn = (5.8*g(1077,354,11,26,-.27)-9*g(1097,367,8,22,-.28)
        +4.5*g(1071,376,9,10,-.27))
wear = (8*g(1066,349,3.8,11,.75)-5*g(1074,350,2.4,8,-.4)
        +7*g(1073,370,4.7,7,.55)+5*g(1085,343,5,6,.45)-5*g(1084,363,6,9,-.6)
        +3.5*g(1068,381,4.2,5,-.4)-3*g(1096,348,5.9,8,.35))
rng=np.random.default_rng(1326)
field=gaussian_filter(rng.normal(size=B.shape[:2]),(1.7,.85))
field/=np.std(field)
wear *= np.clip(1+.30*field,.22,1.8)
results=[('452 · Control',Image.fromarray(B))]
for name,f in [
 ('476 · Giro ancho',turn),
 ('477 · Roce por zonas',wear),
 ('478 · Giro y roce',turn+.78*wear+np.clip(field,-2,2)*.65)
]:
    z=np.uint8(np.clip(np.rint(B.astype(float)+(mask*f)[...,None]),0,255))
    assert np.array_equal(z[~gate],B[~gate])
    assert np.any(z!=B)
    results.append((name,Image.fromarray(z)))
p=Image.new('RGB',(800,942),'#f4ede3')
d=ImageDraw.Draw(p);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
box=(1030,322,1125,404); full=(876,175,1310,434)
for i,(label,m) in enumerate([('Original · anclaje local',near_ref)]+results):
    x=9+(i%3)*266;y=9+(i//3)*470
    d.text((x,y),label,font=font,fill='#38291f')
    for j,k in enumerate([m,Image.blend(near_ref,m,.5)]):
        p.paste(k.crop(box).resize((161,139)),(x+45,y+22+j*142))
    p.paste((aligned if i==0 else m).crop(full).resize((249,148)),(x,y+307))
    sc=(r if i==0 else m).copy();sc.thumbnail((215,104))
    if i!=0:
        # Scene thumbnails are grouped in the last empty cell.
        xx=550+(i%2)*107;yy=487+(i//2)*54
        sc.thumbnail((104,52));p.paste(sc,(xx,yy))
    else:
        d.text((550,468),'Control + variantes, escena',font=font,fill='#38291f')
p.save('PIE_CORREA_A_MASAS_DESGASTE_COTEJO.jpg',quality=84,optimize=True)
