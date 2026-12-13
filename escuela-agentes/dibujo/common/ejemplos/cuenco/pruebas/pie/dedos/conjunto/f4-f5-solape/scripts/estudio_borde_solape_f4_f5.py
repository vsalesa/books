"""Reproduce from prepared pie-correas staging directory; reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
source=Image.fromarray(B)
# Landmarks measured by looking at the registered study, not copied from the original.
floor=(X>=968)&(X<1034)&(Y>=373)&(Y<408)
lower=np.interp(X,[966,972,982,991,999,1006,1011,1018,1026,1033],
                [384,389.5,394,394.3,392.8,388.7,390.5,392.4,393.6,393])
d=Y-lower
receiver=smooth((d-.05)/3.2)*smooth((408-Y)/4)*floor
# 485 splits the wide cast shadow; 486 turns only the skin on the F5 side;
# 487 adds the two isolated operations without touching contour or uppers.
release=20*g(986,399,11,4.7,0)*receiver+15*g(1020,399,10,5,0)*receiver
root=-13*g(1006,392,2.1,3.8,.29)*receiver
skin=smooth((-d-.7)/2.5)*smooth((d+12)/4)*floor*(X>=1003)
roll=-17*g(1014,388,10,4.2,.29)*skin+3.3*grain*g(1014,388,10,4.2,.29)*skin
patches=[release+root,roll,release+root+roll]
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in enumerate(patches,485):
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
panel.save('PIE_F4_F5_BORDE_SOLAPE_COTEJO.jpg',quality=90,optimize=True)
