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
# Keep the tone of the two bands and the stitching fixed. Dark pores get a
# short lit lip displaced up the face; clusters alternate with quiet leather.
rng=np.random.default_rng(1830)
face=np.zeros_like(t)
pits=np.zeros_like(t)
for lo,hi,n in [(914,940,23),(945,971,40),(978,997,14),(1004,1035,37),(1039,1050,11)]:
 for j in range(n):
  xx=rng.uniform(lo,hi); yy=rng.uniform(5.5,13.2)
  lx=rng.uniform(.55,2.1); ly=rng.uniform(.36,1.05); slope=rng.uniform(-.45,.6)
  ex=np.exp(-.5*((X-xx)/lx)**2)
  q=(t-yy-slope*(X-xx))/ly
  amp=rng.uniform(7,22)
  pits+=ex*(-amp*np.exp(-.5*q*q)+.48*amp*np.exp(-.5*((q+1.25)/.8)**2))
for xx,yy,w,h in [(925,11,7,2.8),(956,8.5,6,2.1),(969,12,4,2.8),(1014,10.5,8,2.3),(1034,7,6,1.9)]:
 ex=np.exp(-.5*((X-xx)/w)**2)
 face+=ex*(9*np.exp(-.5*((t-yy+1.5)/h)**2)-11*np.exp(-.5*((t-yy-1.6)/h)**2))
floor=zone
patches=[fade*pits*.72,fade*(pits+face*.6),fade*(pits*1.35+face*1.2)]
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in enumerate(patches,512):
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
panel.save('PIE_SUELA_GRANO_CONTACTO_COTEJO.jpg',quality=90,optimize=True)
