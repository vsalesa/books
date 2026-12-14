"""Run from prepared pie-correas staging. Reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split(chr(10)+'panel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.array(panels[3][1])
right=oldright+.88*add
h=stitch-Y
allowed=(Y>=359)&(Y<=394)&(X>left+.65)&(X<right-2)&(h>1.5)
# Push the leather down around individual anchor points, then fade the thread into them.
lat=lambda yy: float(left[int(round(yy)),0])
def mark(x,y,sx,sy,slope):
 return np.exp(-.5*((X-x-slope*(Y-y))/sx)**2-.5*((Y-y)/sy)**2)
def stroke(entries,style):
 val=np.zeros_like(X,dtype=float)
 for j,(y,h,tilt) in enumerate(entries):
  x=lat(y)+(2.4 if j%2==0 else 3.2)
  x2=lat(y+h)+(3.7 if j%2==0 else 2.75)
  # Leather depressions have broad entry shoulders and narrow dark centers.
  val+=(-6*mark(x,y,1.14,1.48,.24)-10*mark(x+.12,y+.32,.53,.74,.3)
        +5*mark(x-.52,y-.61,.78,1.03,.22))
  val+=(-7*mark(x2,y+h,.79,1.15,.42)+5*mark(x2-.34,y+h-.75,.68,.81,.45))
  u=(Y-y)/h
  taper=np.sin(np.pi*np.clip(u,0,1))**1.25
  center=x+(x2-x)*u+tilt*np.sin(np.pi*np.clip(u,0,1))
  v=X-center
  visible=1 if j!=1 or style==2 else .26
  val+=visible*taper*((16+3*style)*np.exp(-.5*((v+.20)/.63)**2)
     -7*np.exp(-.5*((v-.73)/.49)**2))
 return val
def paint(style):
 entries=[(359.8,4.1,.28),(366.3,4.8,.34),(374.7,3.8,.58),(382.2,5.25,.36),(390.,3.2,-.12)]
 if style==0: entries=entries[1:4]
 weight=allowed*smooth((X-left-.65)/.8)*smooth((h-1.5)/1.2)
 f=np.uint8(np.clip(np.rint(B.astype(float)+(weight*stroke(entries,style))[...,None]),0,255))
 assert np.array_equal(f[~allowed],B[~allowed]) and np.any(f!=B)
 return f
comp=[('Original / Reference',near_ref),('452',Image.fromarray(B))]
for i,j in enumerate(range(3),566):
 f=paint(j); print(i,int(np.count_nonzero(np.any(f!=B,axis=-1))))
 comp.append((str(i),Image.fromarray(f)))

panel=Image.new('RGB',(1260,810),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(comp):
    x,y=i%3*420+10,i//3*405+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near_ref,m,.5)]):
        panel.paste(q.crop((1024,319,1130,410)).resize((151,130)),(x+10+j*168,y+45))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((344,205)),(x+10,y+194))
panel.save('PIE_CORREA_A_COMPRESION_HILO_COTEJO.jpg',quality=91,optimize=True)
