"""Short fibre bundles and anchored crossings, against the 612 study. No reference pixels used."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(9))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split(chr(10)+'variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
prev612=np.uint8(np.clip(np.rint(prev589.astype(float)+(leather+wear+stitchwork+sole_new+.86*heelnew)[...,None]),0,255))
start=Image.fromarray(prev612)
# Build strands in overlapping, finite bundles instead of increasing the
# contrast of the 612 streaks. Ends vary between flat, bevelled, and occluded.
def pack(entries,space):
 out=np.zeros_like(Y,dtype=float)
 for cx,cy,l,rise,angle,curve,amp,edge0 in entries:
  m=(X>=cx-l-2)&(X<=cx+l+2)
  xi=np.flatnonzero(m[0])
  if not len(xi): continue
  sl=slice(int(xi[0]),int(xi[-1])+1)
  dx=X[:,sl]-cx
  dep=space[:,sl]-cy-angle*dx-curve*dx**2
  taper=smooth((dx+l)/edge0)*smooth((l-dx)/1.8)
  out[:,sl]+=amp*taper*(np.exp(-.5*(dep/rise)**2)-.76*np.exp(-.5*((dep-.91)/(rise*1.35))**2))
 return out
rnd=np.random.default_rng(614)
anchors=[(918,10.4,.33,1.8),(929,13.3,-.25,4.0),(943,11.1,.24,4.0),(951,15.2,.43,4.1),(963,10.2,-.25,4.4),(974,14.4,-.14,4.6),(984,11.9,.26,4.1),(995,15.2,-.40,3.8),(1008,11.0,.37,4.6),(1018,13.7,-.25,3.4),(1032,11.4,.43,4.0),(1041,14.1,-.37,2.4)]
lines=[]
for x,y,a,l in anchors:
 for i in range(7):
  # break the pattern where several splinters tuck behind the fibre above.
  lines.append((x+rnd.uniform(-3.3,3.3),y+rnd.uniform(-1.6,1.6),l*rnd.uniform(.48,1.34),
     rnd.uniform(.38,.84),a+rnd.uniform(-.17,.17),rnd.uniform(-.036,.031),rnd.uniform(15,35),rnd.uniform(.8,2.3)))
groups=pack(lines,t)
ends=np.zeros_like(Y,dtype=float)
for x,y,a,l in anchors[1:-1]:
    ends += 12*np.exp(-.5*((X-x-l*.83)/1.1)**2-.5*((t-y-.3)/.55)**2)        -16*np.exp(-.5*((X-x-l*.89)/1.15)**2-.5*((t-y-1.0)/.68)**2)
nonsheet=body*.88+cut*(groups+.95*ends)
# Attach the thread to pinholes rather than giving it more uniform glow.
# Each seam gets a separate, staggered arrangement of curved crossings.
st=np.zeros_like(Y,dtype=float)
root=np.zeros_like(Y,dtype=float)
for m,uu,points in [(inner,.107,[340,348,356,366,376,383]),(outer,.907,[342,350,360,371,380])]:
 for j,yy in enumerate(points):
  x=int(np.argmin(np.abs(u[yy]-uu)))
  sl=(int(np.argmin(np.abs(u[yy+2]-uu)))-int(np.argmin(np.abs(u[yy-2]-uu))))/4.
  dy=Y-yy; dx=X-x-sl*dy
  l=(2,2.8,1.9,3.2)[j%4]; ax=(.54,.59,.63,.45)[j%4]
  bend=.40*np.sin(.8*dy+j)
  d1=dx-ax*dy-bend;d2=dx+.68*ax*dy+.70*bend
  gate=smooth((dy+l)/.75)*smooth((l-dy)/.91)
  c1=np.exp(-.5*(d1/.65)**2); c2=np.exp(-.5*(d2/.76)**2)
  hide=1-.81*np.exp(-.5*((dy-.17)/.94)**2)*c1
  st+=m*gate*(23*c1+16*c2*hide-9*np.exp(-.5*((d1+.65)/1.)**2))
  for zz,dd in [(-l,-ax*l),(l,ax*l),(-l,.68*ax*l),(l,-.68*ax*l)]:
   root+=m*(-15*np.exp(-.5*((dx-dd)/.64)**2-.5*((dy-zz)/.46)**2))
variants={}
for num,m1,m2,m3 in [(614,1,.62,0),(615,1,1,1),(616,.87,.94,1.29)]:
 f=np.uint8(np.clip(np.rint(prev589.astype(float)+(leather+wear+.86*heelnew+m1*nonsheet+((1-m2)*stitchwork+m2*st)+m3*root)[...,None]),0,255))
 ch=np.any(f!=prev612,axis=-1)
 assert ch.any() and not (ch&~(Athread|s_guard)).any()
 print(num,int((ch&Athread).sum()),int((ch&s_guard).sum()),flush=True)
 variants[num]=(Image.fromarray(f),ch)
areas=[('Anclajes en A / Stitch anchors',(1024,325,1131,405),near_ref),('Haces de caña / Cane-like bundles',(907,386,1053,433),aligned)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=int(sys.argv[4]) if len(sys.argv)>4 else 615
study,changed=variants[best]
red=Image.composite(Image.new('RGB',start.size,'#d32130'),start,Image.fromarray(np.uint8(changed)*255))
def lay(dst,src,box,x,y,w,h,near=False):
 q=src.crop(box); f=min(w/q.width,h/q.height); q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.NEAREST if near else Image.Resampling.LANCZOS)
 dst.paste(q,(x+(w-q.width)//2,y+(h-q.height)//2))
ink='#38291f';canvas='#f4ede3'
panel=Image.new('RGB',(1260,824),canvas)
dr=ImageDraw.Draw(panel)
for i,(label,m) in enumerate([('Original',aligned),('452',Image.fromarray(B)),('612',start)]+[(str(n),x[0]) for n,x in variants.items()]):
 x,y=i%3*420,i//3*236
 dr.text((x+15,y+7),label,fill=ink,font=font(18))
 lay(panel,m,foot,x+10,y+30,400,199)
mobile=Image.new('RGB',(880,498),canvas)
md=ImageDraw.Draw(mobile)
rdp=Image.new('RGB',(660,471),canvas)
rd=ImageDraw.Draw(rdp)
rd.text((12,10),f'{best} vs 612 · cambios / changed pixels',fill=ink,font=font(20))
for i,(name,box,ref) in enumerate(areas):
 x=i*630;y=i*249
 dr.text((x+15,478),name,fill=ink,font=font(22))
 md.text((12,y+9),name,fill=ink,font=font(22))
 refined=np.uint8(Athread if i==0 else s_guard)*255
 mask=Image.fromarray(refined)
 mapped=Image.blend(ref,Image.composite(Image.new('RGB',ref.size,'#208c9a'),ref,mask),.42)
 for j,(label,m) in enumerate([('Original',ref),('612',start),(str(best),study),('50 %',Image.blend(ref,study,.5)),('Mapa / Map',mapped),('Cambios / Diff',red)]):
  xx=x+j%3*210; yy=510+j//3*150
  dr.text((xx+14,yy),label,fill=ink,font=font(17))
  lay(panel,m,box,xx+4,yy+22,201,125,j==5)
 for j,(label,m) in enumerate([('Original',ref),('612 · Anterior',start),(f'{best} · Prueba',study),('Rojo · Cambios',red)]):
  md.text((j*220+15,y+43),label,fill=ink,font=font(18))
  lay(mobile,m,box,j*220+7,y+68,206,173,j==3)
 rd.text((330*i+10,45),name,fill=ink,font=font(18))
 lay(rdp,red,box,330*i+5,73,320,152,True)
lay(rdp,red,foot,120,233,420,223,True)
panel.save('PIE_HACES_PUNTADAS_COTEJO.jpg',quality=91,optimize=True)
mobile.save('PIE_HACES_PUNTADAS_MICRORRECORTES.png',optimize=True)
rdp.save('PIE_HACES_PUNTADAS_CAMBIOS.png',optimize=True)
