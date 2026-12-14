"""Studies 620–622: compressed cane-like bundles and the distinct contact plane."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(11))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split(chr(10)+'variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
prev618=np.uint8(np.clip(np.rint(prev612.astype(float)+(1.24*lift*fade+.95*local)[...,None]),0,255))
base=Image.fromarray(prev618)
v=prev618[...,0]*.24+prev618[...,1]*.68+prev618[...,2]*.08
rnd=np.random.default_rng(620)
t=np.clip(relief,0,1)
mid=smooth((X-986)/54)
heel=smooth((X-1120)/75)
kn=np.arange(872,1315,8)
jag=np.interp(X,kn,rnd.uniform(-1,1,len(kn)))
crest=.28+.13*jag
# Vary the width of exposed upper fibres. Broken shadows interrupt the rim
# without carrying the surrounding dark band up into the sole wall.
shade=-26*np.exp(-.5*((t-crest)/.19)**2)*smooth((jag+.53)/1.28)
lit=13*np.exp(-.5*((t-.65-.11*jag)/.2)**2)
contact=-16*smooth((t-.75+.07*jag)/.24)
entries=[]
for x in np.arange(895,1295,3):
 cx=x+rnd.uniform(-2.2,2.2)
 w=np.interp(cx,xk,np.array(lower_y)-np.array(upper_y))
 for row in [.21,.43,.65,.78]:
  l=rnd.uniform(1.0,5.6)*(1 if cx<1025 else .77)
  entries.append((cx+rnd.uniform(-1.3,1.3),w*(row+rnd.uniform(-.095,.095)),l,rnd.uniform(.33,.79),rnd.uniform(-.65,.46),rnd.uniform(-.06,.07),rnd.uniform(12,39),rnd.uniform(.8,2)))
bundles=pack(entries,Y-upper)
collars=[]
for cx in np.arange(1000,1290,7):
 cx+=rnd.uniform(-3.3,3.8)
 w=np.interp(cx,xk,np.array(lower_y)-np.array(upper_y))
 collars.append((cx,w*rnd.uniform(.26,.64),rnd.uniform(1.7,3.0),rnd.uniform(.37,.65),rnd.uniform(-.75,-.24),rnd.uniform(-.04,.04),rnd.uniform(14,32),1.2))
joins=pack(collars,Y-upper)
D={
620: fade*heel*(1.12*shade+lit+contact+.7*bundles+.45*joins),
621: fade*(.23+.72*mid)*(.71*shade+lit+.9*contact+1.12*bundles+.85*joins),
622: fade*(.42+.58*mid)*(.92*shade+1.16*lit+.58*contact+1.13*bundles+1.03*joins-.35*relief_texture)
}
variants={}
for num,d in D.items():
 rgb=np.uint8(np.clip(np.rint(prev618.astype(float)+d[...,None]),0,255))
 ch=np.any(rgb!=prev618,axis=-1)
 assert ch.any() and not (ch&~W).any()
 vals=[round(float(np.mean(d[W&(X>=i)&(X<j)])),1) for i,j in [(887,1018),(1018,1170),(1170,1295)]]
 print(num,int(ch.sum()),vals,flush=True)
 variants[num]=(Image.fromarray(rgb),ch)
selected=int(__import__('os').environ.get('SOLE_STUDY','622'))
im,ch=variants[selected]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
areas=[('Punta / Toe',(887,387,1020,429)),('Centro / Midsole',(1019,352,1173,421)),('Talón / Heel',(1173,314,1299,379))]
def sheet(path,pairs,border=False):
 p=Image.new('RGB',(960,3*144),'#f4ede3')
 d=ImageDraw.Draw(p); w=960//len(pairs)
 for row,(label,box) in enumerate(areas):
  y=row*144
  d.text((12,y+4),label,font=font(18),fill='#38291f')
  for col,(tag,m) in enumerate(pairs):
   x=col*w;d.text((x+12,y+32),tag,font=font(16),fill='#38291f')
   q=m.crop(box); f=min((w-14)/q.width,86/q.height)
   q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.NEAREST if m is red else Image.Resampling.BICUBIC)
   p.paste(q,(x+(w-q.width)//2,y+54+(86-q.height)//2))
 p.save(path)
sheet('PIE_SUELA_FIBRA_Y_APOYO_MICRORRECORTES.png',[('Original',aligned),('618',base),(str(selected),im),('Rojo / Changes',red)])
sheet('PIE_SUELA_FIBRA_Y_APOYO_CAMBIOS.png',[(f'{selected} vs 618 · cambios / changes',red)])
sheet('internal-all.jpg',[('Original',aligned),('618',base)]+[(str(k),v[0]) for k,v in variants.items()])
p=Image.new('RGB',(1200,820),'#f4ede3'); d=ImageDraw.Draw(p)
for j,(tag,m) in enumerate([('Original',aligned),('618',base)]+[(str(k),v[0]) for k,v in variants.items()]+[('Superposición / Overlay 50 %',Image.blend(aligned,im,.5))]):
 x=j%3*400;y=j//3*265
 d.text((x+10,y+5),tag,font=font(18),fill='#38291f')
 p.paste(m.crop(foot).resize((384,229)),(x+8,y+30))
p.paste(Image.open('internal-all.jpg').resize((960,284)),(120,535))
p.save('PIE_SUELA_FIBRA_Y_APOYO_COTEJO.jpg',quality=92,optimize=True)
