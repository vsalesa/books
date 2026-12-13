"""Reproduce from prepared pie-correas staging directory; reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
source=Image.fromarray(B)
# Interior crease only, located by observing the aligned control. Keep the sole
# and the toe silhouettes fixed. Draw separate, asymmetric ramps on both faces.
axis=np.interp(Y,[352,361,371,380,387],[1026,1022.7,1017.8,1011.4,1006.8])
dx=X-axis
box=(X>=997)&(X<1042)&(Y>=352)&(Y<387)&(Y<390)
gate=smooth((Y-353)/7)*smooth((387-Y)/3.2)*box
dark=-21*np.exp(-.5*((dx+.3)/2.0)**2)*gate
# Reflectance on the receiving face stays broader and lighter than the crease,
# and rolls off up the toe; do not make a bright outline.
receive=10*np.exp(-.5*((dx-5.0)/3.7)**2)*gate*smooth((dx-.6)/3)
turn=-11*np.exp(-.5*((dx+5.4)/4.3)**2)*gate*smooth((-dx-.2)/3)
grain_mod=(2.0*grain)*gate*np.exp(-.5*(dx/7)**2)
floor=box
patches=[dark,(dark+receive+turn),(0.80*dark+0.55*receive+1.4*turn+grain_mod)]
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in enumerate(patches,488):
 f=np.uint8(np.clip(np.rint(B.astype(float)+p[...,None]),0,255))
 assert np.array_equal(f[~floor],B[~floor])
 assert np.any(f!=B)
 print(i,int(np.count_nonzero(np.any(f!=B,axis=-1))))
 results.append((str(i),Image.fromarray(f)))
panel=Image.new('RGB',(1260,1040),'#f2ebe1')
D=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
crop=(961,340,1045,424);foot=(876,175,1310,434)
for i,(label,m) in enumerate(results):
 x=(i%3)*420+12;y=(i//3)*520+5
 D.text((x,y),label,font=font,fill='#38291f')
 panel.paste(m.crop(crop).resize((234,234)),(x,y+27))
 panel.paste(Image.blend(aligned,m,.5).crop(crop).resize((146,146)),(x+245,y+27))
 D.text((x+247,y+176),'50 %',font=font,fill='#38291f')
 panel.paste(m.crop(foot).resize((350,209)),(x,y+278))
panel.save('PIE_F4_F5_VALLE_REBOTE_COTEJO.jpg',quality=90,optimize=True)
