"""Study against 589. Execute with prepared pie-correas staging plus the five preceding scripts."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(8))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split(chr(10)+'variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
from scipy.ndimage import gaussian_filter
# A: preserve seam and form masses; ageing varies across the bent face.
# B: independently map the distal face from visible top/bottom edges.
bx=[1114,1126,1140,1154,1164,1174,1180,1186,1191,1196]
btop=np.interp(X,bx,[285,287,290,300,309,318,326,335,342,350])
bbot=np.interp(X,bx,[311,313,316,320,327,337,349,352,355,356])
bv=(Y-btop)/np.maximum(1,bbot-btop)
Q=(X>=1114)&(X<1196)&(bv>.16)&(bv<.83)&(X>right+5.0)
bw=Q*smooth((X-1114)/6)*smooth((1196-X)/7)*smooth((bv-.16)/.14)*smooth((.83-bv)/.14)
assert not ((A&Q)|((Q|A)&edges)).any()
# Directional microtexture in local coordinates; low-frequency value and fine
# pore relief are separate so a scale test can tell them apart.
rng=np.random.default_rng(605)
n=rng.normal(size=Y.shape).astype('float32')
coarse=gaussian_filter(n,2.)-gaussian_filter(n,6.8); coarse/=max(float(coarse.std()),1e-5)
small=gaussian_filter(n,.56)-gaussian_filter(n,1.42); small/=max(float(small.std()),1e-5)
def warped(z,y,x):
 return map_coordinates(z,(y,x),order=1,mode='nearest')
ga=warped(coarse,330+(Y-330)*.76,1080+(X-1080)*1.1+9*np.sin((Y-330)/14))
pa=warped(small,330+(Y-330)*1.05,1080+(X-1080)*1.17+8*np.sin((Y-330)/16))
gb=warped(coarse,304+25*bv,1120+(X-1120)*.85)
pb=warped(small,302+32*bv,1120+(X-1120)*.92)
# soft satin facets, not a row of isolated spots. Texture response on the worn
# plane is mostly transmitted by shallow paired light/shadow and lost in shade.
a_mid=shape*(-30*form(343,18,.48,.20,.004)+20*form(356,15,.31,.16,.002)+13*form(370,13,.63,.14,-.003))
b_mid=bw*(22*np.exp(-.5*((bv-.34)/.22)**2)-17*np.exp(-.5*((bv-.76)/.19)**2))
tex_A=shape*(13*np.clip(ga,-2.1,2.1)+9*np.clip(pa,-2.3,2.3))*(.63+.37*smooth((.8-u)/.48))
tex_B=bw*(11*np.clip(gb,-2.,2.)+7*np.clip(pb,-2.1,2.1))*(.59+.41*smooth((.82-bv)/.59))
# Small dragged creases under tension; hand placed, changing direction with the bend.
creases=np.zeros_like(Y,dtype=float)
for yy,dd,cc,span,ang,k in [(330,4.4,.56,.05,-.021,12),(335,2.8,.47,.045,.02,16),(346,4.1,.37,.045,-.02,22),(350,3.8,.38,.032,.006,19),(361,4.7,.43,.042,.022,20),(372,3.9,.61,.038,.018,17),(378,3.0,.48,.037,-.014,15)]:
 creases+=k*form(yy,dd,cc,span,ang)-.70*k*form(yy+.55,dd*.94,cc+.037,span*.92,ang)
creases*=shape
variants={}
for num,mul,tx,sc in [(605,1,1,0),(606,1.09,1.28,1),(607,.72,1.65,.82)]:
 delta=mul*(a_mid+b_mid)+tx*(tex_A+tex_B)+sc*creases
 f=np.uint8(np.clip(np.rint(prev589.astype(float)+delta[...,None]),0,255))
 ch=np.any(f!=prev589,axis=-1)
 assert ch.any() and not (ch&~(A|Q)).any()
 print(num,int((ch&A).sum()),int((ch&Q).sum()),flush=True)
 variants[num]=(Image.fromarray(f),ch)
areas=[('Cara A / A face',(1026,318,1130,404),near_ref),('Cara B / B face',(1110,286,1203,362),aligned)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=int(sys.argv[4]) if len(sys.argv)>4 else 606
study,changed=variants[best]
red=Image.composite(Image.new('RGB',start.size,'#d32130'),start,Image.fromarray(np.uint8(changed)*255))
def lay(dst,src,box,x,y,w,h,near=False):
 q=src.crop(box); f=min(w/q.width,h/q.height); q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.NEAREST if near else Image.Resampling.LANCZOS)
 dst.paste(q,(x+(w-q.width)//2,y+(h-q.height)//2))
ink='#38291f';canvas='#f4ede3'
panel=Image.new('RGB',(1260,824),canvas)
dr=ImageDraw.Draw(panel)
for i,(label,m) in enumerate([('Original',aligned),('452',Image.fromarray(B)),('589',start)]+[(str(n),x[0]) for n,x in variants.items()]):
 x,y=i%3*420,i//3*236
 dr.text((x+15,y+7),label,fill=ink,font=font(18))
 lay(panel,m,foot,x+10,y+30,400,199)
mobile=Image.new('RGB',(880,498),canvas)
md=ImageDraw.Draw(mobile)
rdp=Image.new('RGB',(660,471),canvas)
rd=ImageDraw.Draw(rdp)
rd.text((12,10),f'{best} vs 589 · cambios / changed pixels',fill=ink,font=font(20))
for i,(name,box,ref) in enumerate(areas):
 x=i*630;y=i*249
 dr.text((x+15,478),name,fill=ink,font=font(22))
 md.text((12,y+9),name,fill=ink,font=font(22))
 refined=np.uint8(A if i==0 else Q)*255
 mask=Image.fromarray(refined)
 mapped=Image.blend(ref,Image.composite(Image.new('RGB',ref.size,'#208c9a'),ref,mask),.42)
 for j,(label,m) in enumerate([('Original',ref),('589',start),(str(best),study),('50 %',Image.blend(ref,study,.5)),('Mapa / Map',mapped),('Cambios / Diff',red)]):
  xx=x+j%3*210; yy=510+j//3*150
  dr.text((xx+14,yy),label,fill=ink,font=font(17))
  lay(panel,m,box,xx+4,yy+22,201,125,j==5)
 for j,(label,m) in enumerate([('Original',ref),('589 · Anterior',start),(f'{best} · Prueba',study),('Rojo · Cambios',red)]):
  md.text((j*220+15,y+43),label,fill=ink,font=font(18))
  lay(mobile,m,box,j*220+7,y+68,206,173,j==3)
 rd.text((330*i+10,45),name,fill=ink,font=font(18))
 lay(rdp,red,box,330*i+5,73,320,152,True)
lay(rdp,red,foot,120,233,420,223,True)
panel.save('PIE_DESGASTE_CARAS_COTEJO.jpg',quality=91,optimize=True)
mobile.save('PIE_DESGASTE_CARAS_MICRORRECORTES.png',optimize=True)
rdp.save('PIE_DESGASTE_CARAS_CAMBIOS.png',optimize=True)
