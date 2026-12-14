"""Repaint the entire visible sole wall in study 612, preserving silhouette and stitching."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(10))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split(chr(10)+'variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
# Hand-read landmarks from the whole foot, near the stitch and the true contact
# with the ground. Do not infer the underside or paint beyond the observed outline.
xk=[887,896,907,920,935,950,966,982,996,1018,1038,1055,1074,1100,1120,1140,1160,1180,1200,1220,1240,1260,1275,1285,1290]
upper_y=[386,391,396.6,400.2,403.9,406,407.4,407.6,406.6,403.6,401.3,396.4,391.7,381.5,376.5,372.0,363.2,356.3,351.1,345.9,341.0,333.0,326.5,320.8,315.8]
lower_y=[394,405,411.5,417,422.5,426.0,427.2,427.4,425.8,421.8,410.3,407.4,399.7,391.5,385.4,379.7,372.4,365.5,358.4,352.0,348.6,342.0,334.5,326.5,320.]
upper=np.interp(X,xk,upper_y)
lower=np.interp(X,xk,lower_y)
relief=(Y-upper)/np.maximum(1,lower-upper)
W=(X>=887)&(X<=1290)&(Y>upper+.6)&(Y<lower-.55)
fade=W*smooth((Y-upper-.6)/1.15)*smooth((lower-.55-Y)/1.35)*smooth((X-887)/13)*smooth((1290-X)/6)
# Cast shadows under the last fibre are narrow, but the broad wall should not
# inherit the charcoal strip. In two paper values, the lighter face and darker
# lower fibres remain distinct. Don't lift leather or paper to hit the target.
value=prev612[...,0].astype(float)*.24+prev612[...,1].astype(float)*.68+prev612[...,2].astype(float)*.08
target=np.interp(X,xk,[115,133,141,148,151,154,156,151,150,151,152,152,148,151,150,154,148,145,151,153,149,150,142,145,145])
model=target+10*np.exp(-.5*((relief-.21)/.25)**2)-33*smooth((relief-.64)/.36)
lift=np.clip(model-value,0,66)
# Extend the tested short overlapping splinters the full visible length. The
# toe, middle, and heel change angle and apparent spacing.
rng=np.random.default_rng(617)
fib=[]
for x in np.arange(891,1291,4.2):
    cx=x+rng.uniform(-2.2,2.4)
    wd=max(3.,float(np.interp(cx,xk,np.array(lower_y)-np.array(upper_y))))
    for j in range(3):
        q=(.18,.44,.69)[j]+rng.uniform(-.10,.14)
        # pack uses local Y units so a grain crossing is not an even grid.
        cy=float(q*wd)
        l=rng.uniform(1.7,5.3)*(1.08 if cx<1025 else .91)
        angle=rng.uniform(-.57,.42)+(0.10 if cx<944 else -.05 if cx>1268 else 0)
        fib.append((cx+rng.uniform(-2,2),cy,l,rng.uniform(.31,.67),angle,rng.uniform(-.07,.06),rng.uniform(11,25),rng.uniform(.8,2)))
relief_texture=pack(fib,Y-upper)
# Retain a smaller part of the 615 bundles in the toe, while sharing the same
# tonal envelope with the rest of the wall.
front=np.where(s_guard,nonsheet-sole_new,0.)
local=fade*(.39*front+relief_texture)
variants={}
for num,m1,m2 in [(617,1,1),(618,1.24,.95),(619,1.08,1.24)]:
 d=m1*lift*fade+m2*local
 f=np.uint8(np.clip(np.rint(prev612.astype(float)+d[...,None]),0,255))
 ch=np.any(f!=prev612,axis=-1)
 assert ch.any() and not (ch&~W).any()
 print(num,int(ch.sum()),*[round(float(np.mean(d[W&(X>=i)&(X<j)])),1) for i,j in [(887,1018),(1018,1170),(1170,1295)]],flush=True)
 variants[num]=(Image.fromarray(f),ch)
areas=[('Punta / Toe',(887,387,1020,429),aligned),('Centro / Midsole',(1019,352,1173,421),aligned),('Talón / Heel',(1173,314,1299,379),aligned)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=618
red=Image.composite(Image.new('RGB',start.size,'#d32130'),start,Image.fromarray(np.uint8(variants[best][1])*255))
panel=Image.new('RGB',(1260,903),'#f4ede3')
d=ImageDraw.Draw(panel)
for i,(label,m) in enumerate([('Original',aligned),('612',start)]+[(str(n),x[0]) for n,x in variants.items()]):
 x,y=i%3*420+10,i//3*250+5
 d.text((x+10,y),label,font=font(18),fill='#38291f')
 panel.paste(m.crop(foot).resize((372,222)),(x+10,y+21))
for i,(label,box,ref) in enumerate(areas):
 x=i*420
 d.text((x+15,514),label,font=font(20),fill='#38291f')
 for j,(tag,m) in enumerate([('Original',ref),('612',start),('618',variants[best][0]),('50 %',Image.blend(ref,variants[best][0],.5))]):
  xx=x+j%2*207; yy=551+j//2*171
  d.text((xx+15,yy),tag,font=font(18),fill='#38291f')
  q=m.crop(box); f=min(182/q.width,142/q.height)
  q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.LANCZOS)
  panel.paste(q,(xx+(207-q.width)//2,yy+22+(142-q.height)//2))
panel.save('PIE_SUELA_CANTO_COMPLETO_COTEJO.jpg',quality=90,optimize=True)
mobile=Image.new('RGB',(880,747),'#f4ede3')
draw=ImageDraw.Draw(mobile)
for i,(label,box,ref) in enumerate(areas):
 y=i*249
 draw.text((16,y+11),label.split(' / ')[0],font=font(22),fill='#38291f')
 for j,(tag,m) in enumerate([('Original',ref),('612 · Anterior',start),('618 · Prueba',variants[best][0]),('Rojo · Cambios',red)]):
  x=220*j
  draw.text((x+15,y+43),tag,font=font(19),fill='#38291f')
  q=m.crop(box); f=min(202/q.width,171/q.height)
  q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.NEAREST if j==3 else Image.Resampling.BICUBIC)
  mobile.paste(q,(x+(220-q.width)//2,y+71+(171-q.height)//2))
mobile.save('PIE_SUELA_CANTO_COMPLETO_MICRORRECORTES.png',optimize=True)
redpanel=Image.new('RGB',(1000,470),'#f4ede3')
rd=ImageDraw.Draw(redpanel)
rd.text((20,12),'618 vs 612 · cambios / changed pixels',font=font(23),fill='#802627')
for i,(label,box,ref) in enumerate(areas):
 x=i*333
 rd.text((x+20,50),label,font=font(19),fill='#38291f')
 q=red.crop(box)
 q=q.resize((round(q.width*1.6),round(q.height*1.6)),Image.Resampling.NEAREST)
 redpanel.paste(q,(x+(333-q.width)//2,77+(170-q.height)//2))
redpanel.paste(red.crop(foot).resize((358,214),Image.Resampling.NEAREST),(321,248))
redpanel.save('PIE_SUELA_CANTO_COMPLETO_CAMBIOS.png',optimize=True)
