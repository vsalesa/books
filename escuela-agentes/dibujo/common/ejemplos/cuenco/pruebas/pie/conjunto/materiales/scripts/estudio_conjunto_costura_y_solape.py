"""Study only. A thread anchors and B visible emergence are independent masks."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(7))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split(chr(10)+'variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
out=Image.new('RGB',(960,760),'#f4ede3')
# B: soften the overbright material on its near edge, with the turn stopping
# against A rather than a second shadow running parallel to it. Never paint A.
xjoin=np.interp(Y,[283,288,295,301,307,312],[1076.5,1080,1084.5,1087.8,1090.9,1093.6])
hi=np.interp(X,[1078,1090,1106,1124,1145],[284.8,283.2,283.7,286.1,291.7])
lo=np.interp(X,[1078,1097,1117,1136,1145],[306,310.4,312,315.2,318])
dj=X-xjoin; v=(Y-hi)/np.maximum(1,lo-hi)
O=(dj>1.8)&(X>=1079)&(X<1132)&(v>.065)&(v<.925)&(X>right+.5)
of=O*smooth((v-.065)/.14)*smooth((.925-v)/.10)*smooth((dj-1.8)/1.1)*smooth((1132-X)/12)
break_width=np.interp(Y,[284,289,293,298,303,307,312],[3.1,4.9,9.3,12.9,7.6,4.4,3.8])
collar=-36*of*smooth((break_width+1.6-dj)/4.2)
turning=19*of*smooth((dj-break_width-1)/7)*np.exp(-.5*((dj-18)/13)**2)*np.exp(-.5*((v-.48)/.25)**2)
b_shift=collar+turning
# A: pairs of entry/exit marks in each seam, shoulders lit independently.
# Align each short span with the edge curve, with the thread dipping at both ends.
edges=inner|outer
def dab(x,y,a,b,angle):
 dx=X-x;dy=Y-y
 return np.exp(-.5*((dx-angle*dy)/a)**2-.5*(dy/b)**2)
seam=np.zeros_like(Y,dtype=float); neck=np.zeros_like(Y,dtype=float)
for row, u_side, events in [
 (inner,.102,[(339,2.1,1.3,24),(346,1.9,1.25,28),(354,2.6,1.4,26),(361,1.7,1.25,32),(371,2.7,1.58,22),(380,2.3,1.25,28),(384,1.3,1.19,22)]),
 (outer,.910,[(340,2,1.19,22),(350,2.5,1.35,21),(357,1.72,1.12,28),(367,2.25,1.4,23),(377,2.04,1.26,19),(383,1.54,1.1,22)])]:
 for k,(yy,l,width,value) in enumerate(events):
  ix=int(np.argmin(np.abs(u[yy]-u_side)))
  sl=float((int(np.argmin(np.abs(u[yy+2]-u_side)))-int(np.argmin(np.abs(u[yy-2]-u_side))))/4)
  direction=-1 if k%3==0 else 1
  neck+=row*(-23*dab(ix-sl*l,yy-l,.82,.72,sl)-19*dab(ix+sl*l+direction*.52,yy+l,.9,.83,sl))
  seam+=row*(value*dab(ix+direction*.49,yy-.42,width,l*.55,sl)-9*dab(ix+direction*1.35,yy+.39,width*.65,l*.74,sl))
assert not (O&edges).any()
variants={}
for n,ow,tw in [(599,1,1),(600,.79,1.27),(601,1.28,.97)]:
 value=ow*b_shift+tw*(neck+seam)
 f=np.uint8(np.clip(np.rint(prev589.astype(float)+value[...,None]),0,255))
 ch=np.any(f!=prev589,axis=-1)
 assert not (ch&~(O|edges)).any()
 print(n,int((ch&O).sum()),int((ch&inner).sum()),int((ch&outer).sum()),flush=True)
 variants[n]=(Image.fromarray(f),ch)
areas=[('Costuras A / A stitching',(1026,324,1130,402),near_ref),('Salida B / B emergence',(1064,276,1144,323),aligned)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=int(sys.argv[4]) if len(sys.argv)>4 else 600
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
 refined=np.uint8(edges if i==0 else O)*255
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
panel.save('PIE_COSTURA_SOLAPE_COTEJO.jpg',quality=91,optimize=True)
mobile.save('PIE_COSTURA_SOLAPE_MICRORRECORTES.png',optimize=True)
rdp.save('PIE_COSTURA_SOLAPE_CAMBIOS.png',optimize=True)
