"""From prepared pie-correas staging: python SCRIPT original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png."""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
base=np.asarray(panels[3][1])
# Work on the nail plate, not on the outline or the bright skin above it.
dx,dy=X-1017.,Y-378.5
u=.87*dx+.49*dy
v=-.49*dx+.87*dy
allowed=((u/11.2)**2+(v/8.1)**2<1)&(Y<387)&(X>=1006)&(X<=1029)
guard=allowed*smooth((387-Y)/2.0)*smooth((X-1006)/1.8)*smooth((1029-X)/1.8)
# Make one short, curved edge toward the neighboring toe. The far side is lost.
def p(c,d,sx,sy):
 return np.exp(-.5*((u-c)/sx)**2-.5*((v-d)/sy)**2)
def side(length,shift):
 e=-4.5+.10*(v+.7)**2+.15*v+shift
 near=u-e
 cap=np.maximum(0,1-((v+.7)/length)**2)**1.1
 valley=-np.exp(-.5*((near+.73)/.77)**2)
 plane=.61*np.exp(-.5*((near-1.6)/1.7)**2)
 return cap*(valley+plane)
soften=-7*p(.5,-.35,4.1,2.95)+3*p(1.0,1.3,4,2.5)
variants=[('Original anclado',aligned),('452 · Control',Image.fromarray(base))]
for label,stroke in [
 ('575 · Borde discontinuo',soften+18*side(3.2,.15)),
 ('576 · Valle y plano',soften+26*side(3.8,.15)),
 ('577 · Giro corto',soften+29*side(2.85,.58)-4*p(-2.2,2.9,1.2,1.7)),
]:
 candidate=np.uint8(np.clip(np.rint(base.astype(float)+(guard*stroke)[...,None]),0,255))
 assert np.array_equal(candidate[~allowed],base[~allowed]) and np.any(candidate!=base)
 print(label,int(np.count_nonzero(np.any(candidate!=base,axis=-1))))
 variants.append((label,Image.fromarray(candidate)))
crop=(984,329,1070,398)
foot=(876,175,1310,434)
sheet=Image.new('RGB',(1260,820),'#f4ede3')
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for i,(label,m) in enumerate(variants):
    x,y=i%3*420+10,i//3*410
    draw.text((x+12,y+7),label,fill='#38291f',font=font)
    for j,q in enumerate([m,Image.blend(aligned,m,.5)]):
        sheet.paste(q.crop(crop).resize((190,152)),(x+10+j*196,y+40))
    draw.text((x+220,y+195),'50 %',fill='#38291f',font=font)
    sheet.paste(m.crop(foot).resize((290,173)),(x+58,y+226))
sheet.save('PIE_F1_BORDE_PERDIDO_UNA_COTEJO.jpg',quality=84,optimize=True)
