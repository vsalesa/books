"""Reproduce from prepared pie-correas staging directory; reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
source=Image.fromarray(B)
# Hand-observed line of the stitching in the control. Do not copy reference pixels.
s=np.interp(X,[900,920,940,960,980,1000,1020,1040,1060],
               [391,400,404,406.5,406.5,406,403.6,399.8,395.5])
t=Y-s
zone=(X>=907)&(X<1053)&(t>3.1)&(t<16)
fade=smooth((X-907)/15)*smooth((1053-X)/18)*smooth((t-3.1)/2.0)*smooth((16-t)/3)*zone
# First establish different plane widths. Avoid making a second seam.
crest=6.7+1.6*np.sin((X-907)/14.5)+.6*np.sin(X/4.2)
low=11.8+.95*np.sin(X/18)
planes=(13*np.exp(-.5*((t-crest)/1.9)**2)-11*np.exp(-.5*((t-low)/2.3)**2))*fade
scuffs=planes*(.67+.27*np.sin((X-910)/7)+.13*np.cos(X/2.5))
rng=np.random.default_rng(1400)
fibers=np.zeros_like(X,dtype=float)
for lo,hi,n in [(910,941,18),(944,979,26),(987,1010,12),(1019,1052,24)]:
 for _ in range(n):
  xx=rng.uniform(lo,hi); depth=rng.uniform(5,13.8)
  wig=rng.uniform(-.13,.14)*(X-xx)
  length=rng.uniform(1.7,7.2); width=rng.uniform(.25,.62)
  ridge=np.exp(-.5*((X-xx)/length)**2)
  p=(t-depth-wig)/width
  fibers+=rng.uniform(2.5,8)*ridge*(np.exp(-.5*p*p)-.74*np.exp(-.5*(p-1.6)**2))
floor=zone
patches=[planes,scuffs,scuffs+.95*fibers*fade]
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in enumerate(patches,491):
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
panel.save('PIE_SUELA_ESPESOR_FIBRAS_COTEJO.jpg',quality=90,optimize=True)
