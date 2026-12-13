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
# Long relief follows the edge but bends within each broken group.
# Evaluate only the masked crop and paste the procedural delta back.
rect=(slice(376,432),slice(905,1057))
x=X[rect]; depth=t[rect]; weight=fade[rect]
fib=np.zeros_like(depth); broad=np.zeros_like(depth)
groups=[(922,10,-.18,7.8),(948,8.5,.15,9.3),(968,11.3,-.24,5.2),(1007,9.6,.15,11.4),(1032,11,-.26,6.2)]
for j,(xx,yy,slope,span) in enumerate(groups):
 dx=x-xx
 q=depth-yy-slope*dx-.60*np.sin(dx/4+j)
 w=np.exp(-.5*(dx/span)**2)
 broad+=w*(11*np.exp(-.5*((q+1.25)/1.17)**2)-9*np.exp(-.5*((q-1.10)/1.36)**2))
 for n,(off,l,slope_alt) in enumerate([(-2.2,.69,-.04),(-.65,.85,.05),(1.35,.61,-.06),(2.65,.49,.07)]):
  xx2=xx+(n-1.5)*1.6
  end=np.exp(-.5*((x-xx2)/(span*l))**2)
  end*=.77+.23*np.cos(dx/(1.7+.3*n)+j*1.65+n)
  h=q-off-slope_alt*dx
  fib+=end*(8*np.exp(-.5*((h+.32)/.49)**2)-10*np.exp(-.5*((h-.45)/.63)**2))
floor=zone
def full(z):
 p=np.zeros_like(t);p[rect]=weight*z
 return p
patches=[full(fib*.85),full(fib*.75+broad*.65),full(fib*.60+broad*1.18)]
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in enumerate(patches,515):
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
panel.save('PIE_SUELA_FIBRAS_COMPRIMIDAS_COTEJO.jpg',quality=90,optimize=True)
