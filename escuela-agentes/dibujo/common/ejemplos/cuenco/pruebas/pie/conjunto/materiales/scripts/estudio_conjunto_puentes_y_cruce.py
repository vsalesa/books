"""Study against 589. Execute with prepared pie-correas staging and five preceding scripts."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(8))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split(chr(10)+'variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
# Keep the masks and the observed order of layers; draw a short continuous thread
# suspended between two anchors with a separate offset contact shadow.
Aupper=inner|outer
loops=np.zeros_like(Y,dtype=float); shorts=np.zeros_like(loops)
for row, us, pairs in [
 (inner,.097,[(338,3.8,1.08,26),(347,4.7,1.18,30),(357,5.3,1.0,28),(370,4.05,1.55,32),(380,4.45,1.1,25)]),
 (outer,.914,[(340,3.4,1.05,23),(351,4.1,1.25,28),(362,5.4,.91,25),(373,3.9,1.43,27),(382,2.2,.9,24)])]:
 for k,(yy,l,width,value) in enumerate(pairs):
  xx=int(np.argmin(np.abs(u[yy]-us)))
  y0,y1=int(yy-l),int(yy+l)
  p0=int(np.argmin(np.abs(u[y0]-us)))+(.5 if k%2 else -.65)
  p1=int(np.argmin(np.abs(u[y1]-us)))-(.5 if k%2 else -.65)
  sl=(p1-p0)/(y1-y0)
  sign=1 if us<.5 else -1
  frac=np.clip((Y-y0)/(y1-y0),0,1)
  arc=p0+(p1-p0)*frac+sign*np.sin(np.pi*frac)*(width+.18)
  gate=smooth(frac/.18)*smooth((1-frac)/.19)
  patch=(Y>=y0)&(Y<=y1)&(np.abs(X-arc)<4.1)
  root=-11*(dab(p0,y0,.83,.76,sl)+dab(p1,y1,.92,.79,sl))
  shadow=-15*gate*np.exp(-.5*((X-arc+.82)/1.08)**2)*patch
  mid=.87+.13*smooth((Y-(yy-2))/2.5)
  gleam=(value*mid*gate*np.exp(-.5*((X-arc-.17)/.84)**2))*patch
  loops+=row*(root+shadow+gleam)
  if k in (1,3):
   yy2=yy+.9
   x0=p0+(p1-p0)*(yy2-y0)/(y1-y0)+sign*width
   q=(Y-yy2)/3.2
   shorts+=row*11*np.exp(-.5*((X-x0+sign*1.1*q)/.56)**2)*smooth(q/.25)*smooth((1-q)/.36)
# Compare upper and lower T-junctions locally. Use placement established in the study;
# the separate registration is reference-only and does not invent hidden geometry.
pos0=np.array([1080.1,285.2]); pos1=np.array([1091.5,309.2])
obs0=np.array([1094.8,282.7]); obs1=np.array([1104.0,308.9])
z=complex(*(obs1-obs0))/complex(*(pos1-pos0)); zz=complex(*obs0)-z*complex(*pos0)
local_ref=aligned.transform(aligned.size,Image.Transform.AFFINE,(z.real,-z.imag,zz.real,z.imag,z.real,zz.imag),resample=Image.Resampling.BICUBIC)
# A's outside face loses its glancing highlight where it crosses B; B responds
# lightly as its broader plane turns toward the light. No dark wedge.
J=(dj> -5.3)&(dj<-.55)&(Y>284.5)&(Y<310.7)&(Y>hi-.4)&(Y<lo+.5)
jf=J*smooth((dj+5.3)/2.3)*smooth((-.55-dj)/.9)*smooth((Y-284.5)/4)*smooth((310.7-Y)/4)
jval=-34*jf*(.57+.43*np.exp(-.5*((Y-299)/6.7)**2))
bwide=of*(17*np.exp(-.5*((dj-12)/9.6)**2)*np.exp(-.5*((v-.47)/.29)**2)-9*np.exp(-.5*((dj-4.8)/4.3)**2)*smooth((v-.43)/.35))
assert not ((O&J)|((O|J)&Aupper)).any()
variants={}
for n,tg,wg,bg in [(602,1,.95,0),(603,1,1,.85),(604,1.13,1.2,1.4)]:
 value=tg*loops+bg*shorts+wg*(jval+bwide)
 f=np.uint8(np.clip(np.rint(prev589.astype(float)+value[...,None]),0,255))
 ch=np.any(f!=prev589,axis=-1)
 assert ch.any() and not (ch&~(Aupper|O|J)).any()
 print(n,*[int((ch&m).sum()) for m in (inner,outer,J,O)],flush=True)
 variants[n]=(Image.fromarray(f),ch)
areas=[('Costuras A / A stitching',(1026,324,1130,402),near_ref),('Cruce A–B / A–B overlap',(1064,276,1144,323),local_ref)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=int(sys.argv[4]) if len(sys.argv)>4 else 603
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
 refined=np.uint8(Aupper if i==0 else (J|O))*255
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
panel.save('PIE_PUENTES_CRUCE_COTEJO.jpg',quality=91,optimize=True)
mobile.save('PIE_PUENTES_CRUCE_MICRORRECORTES.png',optimize=True)
rdp.save('PIE_PUENTES_CRUCE_CAMBIOS.png',optimize=True)
