"""Reproduce from prepared pie-correas staging directory; reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
source=Image.fromarray(B)
# Hand anchors along the SAME seam on the 452 control; no borrowed pixels.
edge=np.interp(X,[900,920,940,960,980,1000,1020,1040,1060],
               [391,400,404,406.5,406.5,406,403.6,399.8,395.5])
t=Y-edge
w1=smooth((X-929)/7)*smooth((958-X)/6)
w2=smooth((X-985)/8)*smooth((1020-X)/8)
floor=((w1+w2)>0)&(t>-3)&(t<4.4)
gate=smooth((t+3)/1.4)*smooth((4.4-t)/1.7)*floor
lum=B.astype(float).mean(axis=-1)
# A robust estimate of the adjacent leather without importing any reference.
below=map_coordinates(lum,[edge+5.2,X],order=1,mode='nearest')
above=map_coordinates(lum,[edge-4.9,X],order=1,mode='nearest')
leather=.48*below+.52*above
glints=np.clip(lum-leather-4,0,45)
knots=smooth((glints-9)/11)
# Change only the light: diffusion of the substrate vs restrained thread crests.
strip=(w1+w2)*gate
peaks=-.73*glints*strip
root=-3.6*np.exp(-.5*((t-1.6)/.78)**2)*knots*strip
# Resist erasing entire runs of thread: surviving glints remain distinct.
keep=.28+.38*(.5+.5*np.cos((X-924)/8.1))+.12*np.sin(X/2.7)
patches=[peaks,(peaks*keep+root),(peaks*keep+root-3.5*np.exp(-.5*(t/.95)**2)*strip)]
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in enumerate(patches,494):
 f=np.uint8(np.clip(np.rint(B.astype(float)+p[...,None]),0,255))
 assert np.array_equal(f[~floor],B[~floor])
 assert np.any(f!=B)
 print(i,int(np.count_nonzero(np.any(f!=B,axis=-1))))
 results.append((str(i),Image.fromarray(f)))
panel=Image.new('RGB',(1260,830),'#f2ebe1')
D=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
crop=(891,376,1060,437);foot=(876,175,1310,434)
for i,(label,m) in enumerate(results):
 x=(i%3)*420+12;y=(i//3)*415+5
 D.text((x,y),label,font=font,fill='#38291f')
 panel.paste(m.crop(crop).resize((234,85)),(x,y+73))
 panel.paste(Image.blend(aligned,m,.5).crop(crop).resize((146,53)),(x+245,y+73))
 D.text((x+247,y+132),'50 %',font=font,fill='#38291f')
 panel.paste(m.crop(foot).resize((350,209)),(x,y+181))
panel.save('PIE_SUELA_PESPUNTE_TRAMOS_COTEJO.jpg',quality=90,optimize=True)
