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
# Reposition the existing interior interface instead of painting a new bright line.
from scipy.ndimage import map_coordinates
def band(cx,w):
 return np.exp(-.5*((X-cx)/w)**2)
def interior(depth,width):
 return np.exp(-.5*((t-depth)/width)**2)
upper=(2.7*band(927,8)-3.4*band(951,12)+3.6*band(983,11)-2.5*band(1020,13))
lower=(-2.2*band(930,12)+3.4*band(960,10)-2.8*band(998,11)+2.5*band(1024,8))
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in [(560,upper*interior(7.5,2.1)),(561,lower*interior(12.1,2.3)),(562,.9*upper*interior(7.5,2.3)+lower*interior(11.9,2.1))]:
 dy=p*fade
 # Keep the sampling coordinate entirely below the protected stitching.
 yy=s+np.clip(t-dy,3.15,15.95)
 warped=np.stack([map_coordinates(B[...,c],(yy,X),order=1) for c in range(3)],axis=-1)
 changed=zone&(abs(dy)>.045)
 f=np.where(changed[...,None],warped,B).astype(np.uint8)
 assert np.array_equal(f[~zone],B[~zone]) and np.any(f!=B)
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
panel.save('PIE_SUELA_CAPAS_DESFASADAS_COTEJO.jpg',quality=90,optimize=True)
