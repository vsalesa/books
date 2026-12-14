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
# Restrict input and output to the lower face, independently of the seam.
from scipy.ndimage import map_coordinates, gaussian_filter
zone=(X>=911)&(X<1048)&(t>9.3)&(t<16.25)
def safe_sample(depth):
 yy=s+depth
 assert np.min(yy-s)>9
 return np.stack([map_coordinates(B[...,c].astype(float),(yy,X),order=1) for c in range(3)],axis=-1)
upper=safe_sample(9.7)
lower=safe_sample(16.)
frac=np.clip((t-9.7)/6.3,0,1)[...,None]
bridge=upper*(1-frac)+lower*frac
def mark(cx,span,depth,rise,width):
 return np.exp(-.5*((X-cx)/span)**2)*np.exp(-.5*((t-depth-rise*(X-cx))/width)**2)
a=mark(928,7.2,12.4,.035,1.7)
b=mark(964,10.4,11.9,-.055,2.1)
c=mark(1013,8.2,12.7,.07,1.85)
guard=zone*smooth((t-9.3)/1.7)*smooth((16.25-t)/1.9)
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in [(563,.92*(a+b)),(564,.98*(a+.77*b+c)),(565,1.15*(.67*a+b+.91*c))]:
 mix=np.clip(guard*p,0,.98)[...,None]
 f=np.uint8(np.clip(np.rint(B.astype(float)*(1-mix)+bridge*mix),0,255))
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
panel.save('PIE_SUELA_BORDES_PERDIDOS_COTEJO.jpg',quality=90,optimize=True)
