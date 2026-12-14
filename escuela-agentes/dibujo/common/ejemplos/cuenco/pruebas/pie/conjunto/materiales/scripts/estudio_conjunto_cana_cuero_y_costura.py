"""Sandalia: cane-like sole and worn leather with crossed thread. Study only."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(8))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split(chr(10)+'variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
# Comparison anchor is the exact 589 reconstruction seen in the user's panel.
# Existing silhouette is immutable. Use a broad value lift on dark leather,
# but suppress the artificial specular spine independently.
Aface=(Y>302)&(Y<390)&(u>.12)&(u<.89)&(h>6.2)&~(inner|outer)
af=Aface*smooth((Y-302)/10)*smooth((390-Y)/5)*smooth((u-.12)/.12)*smooth((.89-u)/.12)*smooth((h-6.2)/5.5)
dark=np.clip((141-colors0.mean(axis=-1))/57,.0,1.35)
leather=af*(19+30*dark-29*form(348,24,.46,.17,.002))
# Put fewer small relief groups across the whole turn; their pale shoulders have
# softer, lower contrast than the fibres visible in the cut sole.
rag=np.zeros_like(Y,dtype=float)
for yy,dx,uu,ww,tilt,k in [
 (314,5,.44,.037,.021,13),(321,4.4,.51,.034,-.02,14),(327,3.8,.40,.043,.018,18),
 (332,6.8,.63,.039,-.019,15),(340,3.5,.36,.049,.018,12),(345,5.9,.52,.039,.023,17),
 (351,5.0,.38,.034,-.031,18),(353,4.1,.64,.041,-.027,17),(361,4.2,.46,.031,.019,17),
 (366,3.3,.57,.047,.021,18),(373,5.0,.38,.044,-.017,12),(375,3.5,.60,.030,-.016,15),
 (381,4.1,.44,.042,.034,14),(383,2.4,.65,.040,.026,13)]:
 rag+=k*form(yy,dx,uu,ww,tilt)-.73*k*form(yy+.7,dx*.91,uu+.033,ww*.81,tilt)
wear=rag*af
# Crossings on the two sewn edges. Unequal curved spans, recessed endings and
# two passes sorted back-to-front, not one row of a single rectangular dash.
Athread=inner|outer
stitchwork=np.zeros_like(Y,dtype=float)
for m,uu,yylist in [(inner,.104,[340,348,355,365,376,383]),(outer,.908,[342,352,360,374,382])]:
 for j,yy in enumerate(yylist):
  x=int(np.argmin(np.abs(u[yy]-uu)))
  sl=(int(np.argmin(np.abs(u[yy+2]-uu)))-int(np.argmin(np.abs(u[yy-2]-uu))))/4.
  dys=Y-yy; dx=X-x-sl*dys
  l=(2.7,3.5,2.3,4.1)[j%4]
  e=np.exp(-.5*(dys/l)**4)
  xw=.69+.12*(j%3); twist=(.36,.62,.44)[j%3]; wave=.37*np.sin(dys*.7+j)
  d1=dx-twist*dys-wave
  d2=dx+(.78*twist)*dys+wave
  over=np.exp(-.5*(d1/xw)**2); under=np.exp(-.5*(d2/(xw*.94))**2)
  occl=1-.78*np.exp(-.5*((dys-.3)/.93)**2)*over
  stitchwork+=m*e*(-9*np.exp(-.5*((d1+1.05)/1.15)**2)+18*over+14*under*occl)
# Plant fibre look: overlapping splinters with unequal widths and a pale exposed
# edge, not evenly lit layers. Explicitly protect the old stitch row above t=7.5.
cane=np.zeros_like(Y,dtype=float)
rnd=np.random.default_rng(614)
for i,(c0,c1,z0,z1,a0,a1) in enumerate([(911,949,8.4,16.9,14,24),(936,987,9.1,19.5,14,23),(971,1022,8.5,17.4,13,22),(1003,1050,9.,17.,12,24)]):
 for k in range(24):
  x0=rnd.uniform(c0,c1); yy=rnd.uniform(z0,z1); width=rnd.uniform(.33,.73)
  ll=rnd.uniform(1.7,7.1); sl=rnd.uniform(-.42,.37); bump=rnd.uniform(-.05,.05)
  seg=X-x0
  pp=t-yy-sl*seg-bump*seg**2
  window=np.exp(-.5*(seg/ll)**4)
  k0=rnd.uniform(a0,a1)
  cane+=k0*window*np.exp(-.5*(pp/width)**2)-.76*k0*window*np.exp(-.5*((pp+.80)/(1.11*width))**2)
body=cut*(18+22*smooth((bottom-1.6-t)/4.5)*(1-.36*np.exp(-.5*((t-14.2)/1.9)**2)))
sole_new=body+cut*cane
# Heel D: keep existing inner stitch path and silhouette; lighten only visible leather,
# not the whole heel, with a broader soft turning plane above the seat.
heelmask=d_leather
heelnew=heel_fade*(12+20*dark)*(.77+.23*np.exp(-.5*((rel-10.4)/3.3)**2))
heelnew*=heelmask
assert not ((Aface&Athread)|((Aface|Athread)&(s_guard|heelmask))|(s_guard&heelmask)).any()
variants={}
for num,m1,m2,m3,m4 in [(611,.82,.77,.94,0),(612,1,1,1,.86),(613,1.14,1.13,.91,1)]:
 delta=m1*leather+m2*(wear+stitchwork)+m3*sole_new+m4*heelnew
 f=np.uint8(np.clip(np.rint(prev589.astype(float)+delta[...,None]),0,255))
 ch=np.any(f!=prev589,axis=-1)
 assert ch.any() and not (ch&~(Aface|Athread|s_guard|heelmask)).any()
 print(num,*[int((ch&m).sum()) for m in (Aface,Athread,s_guard,heelmask)],flush=True)
 variants[num]=(Image.fromarray(f),ch)
x0,x1=complex(1222,341),complex(1286,325)
y0,y1=complex(1224,346),complex(1290,333)
z=(y1-y0)/(x1-x0); p=y0-z*x0
href=aligned.transform(aligned.size,Image.Transform.AFFINE,(z.real,-z.imag,p.real,z.imag,z.real,p.imag),resample=Image.Resampling.BICUBIC)
areas=[('Cuero y cosido de A',(1024,303,1130,410),near_ref),('Talón / Heel',(1203,282,1307,362),href),('Suela de fibra / Fibre sole',(907,386,1053,433),aligned)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=612
red=Image.composite(Image.new('RGB',start.size,'#d32130'),start,Image.fromarray(np.uint8(variants[best][1])*255))
panel=Image.new('RGB',(1260,903),'#f4ede3')
d=ImageDraw.Draw(panel)
for i,(label,m) in enumerate([('Original',aligned),('589',start)]+[(str(n),x[0]) for n,x in variants.items()]):
 x,y=i%3*420+10,i//3*250+5
 d.text((x+10,y),label,font=font(18),fill='#38291f')
 panel.paste(m.crop(foot).resize((372,222)),(x+10,y+21))
for i,(label,box,ref) in enumerate(areas):
 x=i*420
 d.text((x+15,514),label,font=font(20),fill='#38291f')
 for j,(tag,m) in enumerate([('Original',ref),('589',start),('612',variants[best][0]),('50 %',Image.blend(ref,variants[best][0],.5))]):
  xx=x+j%2*207; yy=551+j//2*171
  d.text((xx+15,yy),tag,font=font(18),fill='#38291f')
  q=m.crop(box); f=min(182/q.width,142/q.height)
  q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.LANCZOS)
  panel.paste(q,(xx+(207-q.width)//2,yy+22+(142-q.height)//2))
panel.save('PIE_CANA_CUERO_COSTURA_COTEJO.jpg',quality=90,optimize=True)
mobile=Image.new('RGB',(880,747),'#f4ede3')
draw=ImageDraw.Draw(mobile)
for i,(label,box,ref) in enumerate(areas):
 y=i*249
 draw.text((16,y+11),label.split(' / ')[0],font=font(22),fill='#38291f')
 for j,(tag,m) in enumerate([('Original',ref),('589 · Anterior',start),('612 · Prueba',variants[best][0]),('Rojo · Cambios',red)]):
  x=220*j
  draw.text((x+15,y+43),tag,font=font(19),fill='#38291f')
  q=m.crop(box); f=min(202/q.width,171/q.height)
  q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.NEAREST if j==3 else Image.Resampling.BICUBIC)
  mobile.paste(q,(x+(220-q.width)//2,y+71+(171-q.height)//2))
mobile.save('PIE_CANA_CUERO_COSTURA_MICRORRECORTES.png',optimize=True)
redpanel=Image.new('RGB',(1000,470),'#f4ede3')
rd=ImageDraw.Draw(redpanel)
rd.text((20,12),'612 vs 589 · cambios / changed pixels',font=font(23),fill='#802627')
for i,(label,box,ref) in enumerate(areas):
 x=i*333
 rd.text((x+20,50),label,font=font(19),fill='#38291f')
 q=red.crop(box)
 q=q.resize((round(q.width*1.6),round(q.height*1.6)),Image.Resampling.NEAREST)
 redpanel.paste(q,(x+(333-q.width)//2,77+(170-q.height)//2))
redpanel.paste(red.crop(foot).resize((358,214),Image.Resampling.NEAREST),(321,248))
redpanel.save('PIE_CANA_CUERO_COSTURA_CAMBIOS.png',optimize=True)
