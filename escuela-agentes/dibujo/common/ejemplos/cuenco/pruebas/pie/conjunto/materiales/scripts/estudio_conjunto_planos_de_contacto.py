"""Study only. Run in prepared pie-correas staging with the four preceding script paths."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(7))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split('variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
# Rebuild broad, uneven value planes on either side of observed contacts; reference pixels
# are never composited into the candidate. Start from 589, not the rejected 591 accents.
refined_bed=np.interp(X,[1240,1247,1253,1260,1268,1274,1280,1285],[330.3,328.4,326.8,325,321.3,317.8,311.2,305])
d=Y-refined_bed
rear_width=np.interp(X,[1239,1247,1255,1262,1271,1277,1282,1285],[2.,4.7,6.2,5.9,5.0,4.0,3.8,1.8])
# Keep clear of the seam running up the far side and the leather-to-skin edge.
rear_envelope=smooth((X-1239)/7)*smooth((1288-X)/6)
d_seat=(d>.05)&(d<rear_width)&(X>1239)&(X<1288)&(off<2.6)
seat=d_seat*rear_envelope*smooth(d/1.1)*smooth((rear_width-d)/1.7)
d_wall=(d<=.05)&(d>-4.0)&(X>=1244)&(X<=1285)&(rel>6)&(rel<17)
wall=d_wall*rear_envelope*smooth((4+d)/2)*smooth((rel-6)/2)*smooth((17-rel)/2)
rear_contact=-39*seat*(.72+.28*np.exp(-.5*((X-1269)/9)**2))-15*wall
# Retain a small light on the receiving plane well away from the contact and the stitched rim.
rebate=13*seat*np.exp(-.5*((d-.77*rear_width)/1.2)**2)*(1-.83*np.exp(-.5*((X-1267)/5.5)**2))
# Sole: separate rim's receiving surface from cross section. Preserve the stitch
# band (t 0..7.5); plane transition drops as thickness varies along its contour.
sx=np.array([907,920,933,946,956,971,983,996,1008,1020,1032,1047,1053])
junction=np.interp(X,sx,[12.2,12.7,12.3,14.4,13.2,11.9,13,12.4,13.1,14.1,12.0,12.6,11.9])
bottom=np.interp(X,sx,[15.3,17.1,18.3,19.5,20.2,19.8,19.2,18.2,17.8,17.7,17.3,16.3,14.2])
s_guard=(X>907)&(X<1053)&(t>7.5)&(t<bottom-.2)
cut=s_guard*smooth((X-907)/13)*smooth((1053-X)/10)*smooth((t-7.5)/1.5)*smooth((bottom-.2-t)/1.8)
texture_lights=np.interp(X,sx,[.43,.88,.61,1,.65,.82,.59,.9,.51,.76,.83,.47,.3])
# Paint two value masses first, then a soft irregular turn. Directional fibers
# are subordinate to that change in cross-section, not a row of repeated marks.
mass=cut*(31*np.exp(-.5*((t-(junction-1.6))/2.15)**2)*texture_lights-21*smooth((t-junction+.15)/2.5))
rng=np.random.default_rng(593)
fiber=np.zeros_like(Y,dtype=float)
for xc in np.sort(rng.uniform(912,1048,50)):
 xci=int(xc)
 jb=np.interp(xc,sx,[12.2,12.7,12.3,14.4,13.2,11.9,13,12.4,13.1,14.1,12.0,12.6,11.9])
 f=jb+rng.uniform(-2.2,4.4); width=rng.uniform(.25,.68); run=rng.uniform(.75,4.2); slope=rng.uniform(-.39,.33)
 k=rng.uniform(7,22)
 fiber+=k*flake2(xc,f,run,width,slope)-.7*k*flake2(xc+.15,f+.63,run*.92,width*1.14,slope)
fiber*=cut
colors0=prev589.astype(float)
variants={}
for n,vh,vs,vt in [(593,1,1,0),(594,1,1,.83),(595,1.23,1.26,.98)]:
 delta=vh*(rear_contact+rebate)+vs*mass+vt*fiber
 f=np.uint8(np.clip(np.rint(colors0+delta[...,None]),0,255))
 ch=np.any(f!=prev589,axis=-1)
 assert not (ch&~(d_seat|d_wall|s_guard)).any() and not (ch&(inner|outer|A)).any()
 assert not ((d_seat|d_wall)&s_guard).any()
 print(n,int((ch&(d_seat|d_wall)).sum()),int((ch&s_guard).sum()))
 variants[n]=(Image.fromarray(f),ch)
x0,x1=complex(1222,341),complex(1286,325)
y0,y1=complex(1224,346),complex(1290,333)
z=(y1-y0)/(x1-x0); p=y0-z*x0
href=aligned.transform(aligned.size,Image.Transform.AFFINE,(z.real,-z.imag,p.real,z.imag,z.real,p.imag),resample=Image.Resampling.BICUBIC)
areas=[('Talón / Heel',(1205,283,1307,362),href),('Suela / Sole',(907,386,1053,433),aligned)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=int(sys.argv[4]) if len(sys.argv)>4 else 594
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
 refined=np.uint8(d_seat|d_wall if i==0 else s_guard)*255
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
panel.save('PIE_PLANOS_CONTACTO_COTEJO.jpg',quality=91,optimize=True)
mobile.save('PIE_PLANOS_CONTACTO_MICRORRECORTES.png',optimize=True)
rdp.save('PIE_PLANOS_CONTACTO_CAMBIOS.png',optimize=True)
