"""From prepared pie-correas staging: python SCRIPT original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png."""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
# Follow the study's tonal slope: the reference is never used in this block.
from scipy.ndimage import map_coordinates
base = np.asarray(panels[3][1])
tone = gaussian_filter(base.astype(float).mean(axis=-1),2.6)
gy,gx = np.gradient(tone)
hyp = np.maximum(.25,np.hypot(gx,gy))
tx,ty = -gy/hyp,gx/hyp
# Open sloping strip following F1's lateral flank, tapering before skin/leather contact.
edge = np.interp(Y,[347,354,362,370,379,386],[1045,1050,1051,1047,1040,1032])
near = X-edge
protect_nail = smooth((np.hypot((X-1017)*.85,(Y-378)*1.25)-11)/7)
mask = (smooth((Y-345)/11)*smooth((386-Y)/7)*smooth((near+22)/8)*
        smooth((-near+1)/7)*protect_nail)
rng=np.random.default_rng(26527)
raw=gaussian_filter(rng.normal(size=mask.shape),.42)
foot_slope=np.clip(hyp/3.5,.30,1)
variants=[('Original anclado',aligned),('452 · Control',Image.fromarray(base))]
for label,span,white,dark in [('527 · Trama corta',.9,13,6),('528 · Trama al giro',1.8,18,8),('529 · Presión al giro',2.45,22,10)]:
    weave = sum(map_coordinates(raw,[Y+t*ty,X+t*tx],order=1,mode='nearest')
                for t in (-span,-span/2,0,span/2,span))/5
    weave/=max(.01,weave[mask>.25].std())
    pressure=np.clip((178-tone)/43,.12,.91)
    grain=white*np.maximum(weave-.70,0)-dark*np.maximum(.22-weave,0)*pressure
    weight=mask*foot_slope
    change=weight*(grain-(weight*grain).sum()/weight.sum())
    candidate=np.uint8(np.clip(np.rint(base.astype(float)+change[...,None]),0,255))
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
sheet.save('PIE_F1_GRAFITO_DIRECCION_COTEJO.jpg',quality=84,optimize=True)
