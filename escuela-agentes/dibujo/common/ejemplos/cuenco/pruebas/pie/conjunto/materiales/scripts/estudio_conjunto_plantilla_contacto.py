"""Study against 589; run from prepared pie-correas staging with five preceding scripts."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(8))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split(chr(10)+'variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
# Heel: infer a small receiving shelf from the visible strap seat and welt junctions.
# Light on the shelf is broad and fades before the existing stitch. No new line.
hx=np.array([1234,1241,1248,1254,1262,1269,1275,1280,1285])
low=np.interp(X,hx,[336.4,334.8,332.9,330.7,327.5,323.7,319.7,314.7,308.7])
high=np.interp(X,hx,[333.6,330.8,328.7,326.6,323.8,320.3,316.6,311.1,306.2])
w=(Y-high)/np.maximum(1,low-high)
H=(w>0)&(w<1)&(X>=1234)&(X<=1285)
hm=H*smooth((X-1234)/9)*smooth((1285-X)/7)
heel_top=hm*24*smooth(w/.38)*smooth((1-w)/.37)*(1-.59*np.exp(-.5*((X-1254)/4.3)**2))
heel_seat=-hm*22*smooth(w/.24)*smooth((.48-w)/.33)*np.exp(-.5*((X-1260)/7.6)**2)
# Front: a visible shelf between toe pads and the stitching, not a rim traced in white.
# Gaps between pads leave room for broad value. Shape of the foot does not move.
fx=np.array([915,926,939,950,960,971,980,991,1001,1014,1024,1034,1047])
begin=np.interp(X,fx,[-6.3,-7.2,-6.1,-7.4,-5.7,-8.4,-6.3,-7.9,-6,-8.1,-5.4,-5.0,-3.3])
end=np.interp(X,fx,[-1.4,-1.7,-1.4,-1.4,-1.5,-1.7,-1.6,-1.5,-1.4,-1.4,-1.5,-1.6,-1.6])
relv=(t-begin)/np.maximum(1,end-begin)
T=(relv>0)&(relv<1)&(X>=915)&(X<=1047)
tm=T*smooth((X-915)/10)*smooth((1047-X)/12)
tone=np.interp(X,fx,[.37,.54,.88,.69,.79,.69,.94,.67,.85,.67,.79,.58,.35])
contact=0.
for xpos,span,k in [(930,6,20),(948,5.1,19),(968,6.1,24),(987,4.4,21),(1005,5.4,26)]:
 contact+=k*np.exp(-.5*((X-xpos)/span)**2)*smooth(relv/.19)*smooth((.57-relv)/.41)
fore_top=tm*(31*tone*smooth(relv/.52)*smooth((1-relv)/.38)-contact)
# Compress the old stripe in the sidewall with medium-scale fibres and lost edges.
# No highlight is drawn parallel to the stitching.
fib=np.zeros_like(Y,dtype=float)
rnd=np.random.default_rng(596)
for cx in rnd.uniform(919,1043,39):
 dep=rnd.uniform(9.7,17.); sx=rnd.uniform(1,6.8); sy=rnd.uniform(.33,.9); sl=rnd.uniform(-.24,.24); k=rnd.uniform(6,19)
 fib+=k*flake2(cx,dep,sx,sy,sl)-.62*k*flake2(cx+.34,dep+.85,sx*.93,sy,sl)
side=cut*(fib+9*np.sin((X+6*t)*.102)*np.exp(-.5*((t-13.2)/2.9)**2))
assert not (H&(T|s_guard)).any() and not (T&s_guard).any()
variants={}
for n,hk,fk,sk in [(596,.83,.94,0),(597,.94,1.08,.90),(598,1.13,.91,1.27)]:
 delta=hk*(heel_top+heel_seat)+fk*fore_top+sk*side
 f=np.uint8(np.clip(np.rint(colors0+delta[...,None]),0,255))
 ch=np.any(f!=prev589,axis=-1)
 assert not (ch&~(H|T|s_guard)).any() and not (ch&(inner|outer|A)).any()
 print(n,*[int((ch&m).sum()) for m in (H,T,s_guard)],flush=True)
 variants[n]=(Image.fromarray(f),ch)
x0,x1=complex(1222,341),complex(1286,325)
y0,y1=complex(1224,346),complex(1290,333)
z=(y1-y0)/(x1-x0); p=y0-z*x0
href=aligned.transform(aligned.size,Image.Transform.AFFINE,(z.real,-z.imag,p.real,z.imag,z.real,p.imag),resample=Image.Resampling.BICUBIC)
areas=[('Talón / Heel',(1205,283,1307,362),href),('Suela / Sole',(907,386,1053,433),aligned)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=int(sys.argv[4]) if len(sys.argv)>4 else 597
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
 refined=np.uint8(H if i==0 else (T|s_guard))*255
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
panel.save('PIE_PLANTILLA_CONTACTO_COTEJO.jpg',quality=91,optimize=True)
mobile.save('PIE_PLANTILLA_CONTACTO_MICRORRECORTES.png',optimize=True)
rdp.save('PIE_PLANTILLA_CONTACTO_CAMBIOS.png',optimize=True)
