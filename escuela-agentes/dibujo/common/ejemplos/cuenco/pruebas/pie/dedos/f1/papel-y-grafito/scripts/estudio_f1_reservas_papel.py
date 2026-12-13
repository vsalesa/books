"""From prepared pie-correas staging: python SCRIPT original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png."""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
base = np.asarray(panels[3][1])
xc, yc = X-1039, Y-369
u, v = .66*xc-.75*yc, .75*xc+.66*yc
mask = smooth((1-(u/21)**2-(v/13)**2)/.73)
rng = np.random.default_rng(26524)
def band(sigma):
    n = gaussian_filter(rng.normal(size=mask.shape),sigma)
    return n/n[mask>.25].std()
fibers, islands = band(.45), band((.9,1.35))
pressure = np.clip(.67+.21*islands,.24,1)
variants = [('Original anclado',aligned),('452 · Control',Image.fromarray(base))]
for label,noise,thr,ampl in [('524 · Reservas finas',fibers,.73,10),('525 · Reservas agrupadas',.66*fibers+.34*islands,.72,15),('526 · Presión variable',.55*fibers+.45*islands,.55,20)]:
    reserve = np.maximum(0,noise-thr)
    deposit = np.maximum(0,-noise+.24)
    change = mask*(ampl*reserve-ampl*.62*pressure*deposit)
    for _ in range(2):
        change -= mask * (change.sum()/mask.sum())
    candidate = np.uint8(np.clip(np.rint(base.astype(float)+change[...,None]),0,255))
    assert np.array_equal(candidate[mask==0],base[mask==0])
    assert np.any(candidate!=base)
    print(label,int(np.count_nonzero(np.any(candidate!=base,axis=-1))),float(np.mean(change[mask>0])))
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
sheet.save('PIE_F1_SOMBRA_RESERVAS_COTEJO.jpg',quality=84,optimize=True)
