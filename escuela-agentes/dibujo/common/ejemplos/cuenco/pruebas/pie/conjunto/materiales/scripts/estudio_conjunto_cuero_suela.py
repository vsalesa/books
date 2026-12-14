"""Run from pie-correas staging with the two upstream reproducible scripts as args 4/5."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(5))
ns={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split('A=[(')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
prev585=np.uint8(np.clip(np.rint(B.astype(float)+(field(38,40,.095,.25,17)+thread)[...,None]),0,255))
start=Image.fromarray(prev585)
foot=(876,175,1310,434)
# A: broaden worn quiet planes away from the specular streak. Irregular small facets
# are individually placed, sharing a light wall/shadow wall, not a random grain overlay.
A=(Y>=316)&(Y<=389)&(u>.15)&(u<.855)&(h>6.5)
shape=smooth((Y-316)/9)*smooth((389-Y)/6)*smooth((u-.15)/.1)*smooth((.855-u)/.11)*smooth((h-6.5)/6)*A
planes=-22*form(336,8,.49,.15,.009)-24*form(355,5.6,.59,.22,-.018)+19*form(350,7,.28,.14,.006)-20*form(374,6,.45,.20,.01)+13*form(382,4,.34,.18,-.009)
chips=np.zeros_like(Y,dtype=float)
for yy,uu,v,wid,dep,slope in [(329,.43,13,.065,2.1,.022),(338,.5,20,.077,3,-.03),(346,.335,18,.092,2.3,.018),(348,.53,10,.052,1.9,-.014),(357,.37,15,.058,3.8,.013),(360,.63,14,.064,2,-.019),(366,.445,19,.085,2.7,.023),(373,.67,16,.077,3.1,-.027),(381,.47,13,.06,2.4,.01)]:
    chips+=v*form(yy,dep,uu,wid,slope)-.65*v*form(yy+1.6,dep*.75,uu+.033,wid*.85,slope)
a=shape*(planes+chips)
# D: face on the heel strap plus the contact received by the footbed. Independent
# hand-placed paths, bounded away from the existing line of sole stitching.
heel_x=np.interp(Y,[291,299,306,313,319,323],[1261,1256,1250,1241,1237,1235])
bed_y=np.interp(X,[1241,1247,1255,1263,1271,1277,1282],[333,332,329.8,327,323.1,318.7,313.3])
rel=X-heel_x; off=Y-bed_y
d_leather=(Y>=299)&(Y<=324)&(rel>3)&(rel<17)&(off<-3)
d_bed=(X>=1240)&(X<=1282)&(off>=-3)&(off<2.2)
assert not (d_leather & d_bed).any()
roll=(17-rel)
heel_fade=smooth((Y-299)/6)*smooth((324-Y)/5)*smooth((rel-3)/3)*smooth(roll/3)*smooth((-off-3)/3)
leather=d_leather*heel_fade*(26*np.exp(-.5*((rel-10.5)/3.3)**2)-11*np.exp(-.5*((rel-5.5)/2.3)**2))
bed=d_bed*13*smooth((X-1240)/8)*smooth((1282-X)/7)*smooth((off+3)/1.5)*smooth((2.2-off)/1.1)
# Sole: within existing front lower face, broken grain groups and darker inter-layer seats;
# no sampled seam, no luminance-based segmentation.
s=np.interp(X,[900,920,940,960,980,1000,1020,1040,1060],[391,400,404,406.5,406.5,406,403.6,399.8,395.5])
t=Y-s
S=(X>=911)&(X<1048)&(t>9.3)&(t<16.25)
protect=S*smooth((t-9.3)/1.25)*smooth((16.25-t)/1.1)*smooth((X-911)/8)*smooth((1048-X)/9)
def flake(cx,y,length,height,slope):
 return np.exp(-.5*((X-cx)/length)**2-.5*((t-y-slope*(X-cx))/height)**2)
b=np.zeros_like(Y,dtype=float)
for x,y,n,angle in [(921,12.2,3.8,.15),(933,13.3,5.1,-.085),(951,11.3,4.7,.06),(966,13.1,4.4,-.14),(975,12.15,3.2,.085),(990,11.9,5.1,.055),(1004,13.8,4.2,-.07),(1017,12.1,5.5,.1),(1036,11.5,3.5,-.05)]:
 b+=26*flake(x,y,n,.75,angle)-20*flake(x-1.6,y+1.7,n*1.1,1.25,angle)
sole=protect*b
D=d_leather|d_bed
assert not ((A&D)|(D&S)|(A&S)).any()
cands={}
for n,v,guard in [(587,a,A),(588,leather+bed+sole,D|S),(589,a+leather+bed+sole,A|D|S)]:
 f=np.uint8(np.clip(np.rint(prev585.astype(float)+v[...,None]),0,255))
 ch=np.any(f!=prev585,axis=-1)
 assert ch.any() and not (ch&~guard).any()
 report=[int((ch&m).sum()) for m in [A,d_leather,d_bed,S]]
 print(n,report)
 cands[n]=(Image.fromarray(f),ch)
x0,x1=complex(1222,341),complex(1286,325)
y0,y1=complex(1224,346),complex(1290,333)
z=(y1-y0)/(x1-x0); p=y0-z*x0
heel_ref=aligned.transform(aligned.size,Image.Transform.AFFINE,(z.real,-z.imag,p.real,z.imag,z.real,p.imag),resample=Image.Resampling.BICUBIC)
areas=[('Empeine / Instep',(1024,303,1130,410),near_ref),('Talón / Heel',(1203,282,1307,362),heel_ref),('Suela / Sole',(910,390,1049,433),aligned)]
def font(px):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',px)
def tile(im,source,box,x,y,w,ht):
 q=source.crop(box); q.thumbnail((w,ht),Image.Resampling.LANCZOS)
 im.paste(q,(x+(w-q.width)//2,y+(ht-q.height)//2))
red=Image.composite(Image.new('RGB',start.size,'#d32130'),start,Image.fromarray(np.uint8(cands[589][1])*255))
panel=Image.new('RGB',(1260,1020),'#f4ede3')
d=ImageDraw.Draw(panel)
for i,(label,m) in enumerate([('Original',aligned),('585',start)]+[(str(n),x[0]) for n,x in cands.items()]):
 x,y=i%3*420+10,i//3*252+8
 d.text((x+10,y),label,font=font(18),fill='#38291f')
 panel.paste(m.crop(foot).resize((372,222)),(x+10,y+23))
for i,(label,box,ref) in enumerate(areas):
 x=420*i
 d.text((x+20,522),label,font=font(19),fill='#38291f')
 for j,(label2,v) in enumerate([('Original',ref),('585',start),('589',cands[589][0]),('50 %',Image.blend(ref,cands[589][0],.5))]):
  xx=x+10+j%2*200; yy=559+j//2*222
  d.text((xx+10,yy),label2,font=font(18),fill='#38291f')
  tile(panel,v,box,xx,yy+22,190,185)
panel.save('PIE_TRES_ZONAS_MATERIALES_COTEJO.jpg',quality=90,optimize=True)
redpanel=Image.new('RGB',(1260,513),'#f4ede3')
rd=ImageDraw.Draw(redpanel)
rd.text((20,12),'589 frente a / vs 585 · cambios / changed pixels',font=font(23),fill='#802627')
for i,(label,box,ref) in enumerate(areas):
 x=420*i
 rd.text((x+20,50),label,font=font(19),fill='#38291f')
 q=red.crop(box)
 q=q.resize((int(q.width*1.9),int(q.height*1.9)),Image.Resampling.NEAREST)
 redpanel.paste(q,(x+(420-q.width)//2,81+(210-q.height)//2))
redpanel.paste(red.crop(foot).resize((358,214),Image.Resampling.NEAREST),(450,291))
redpanel.save('PIE_TRES_ZONAS_MATERIALES_CAMBIOS.png',optimize=True)
# Mobile comparison: one row per area; same crop and scale across all four columns.
crop=Image.new('RGB',(880,747),'#f4ede3')
cd=ImageDraw.Draw(crop)
for i,(label,box,ref) in enumerate(areas):
 y=i*249
 cd.text((16,y+11),label.split(' / ')[0],font=font(22),fill='#38291f')
 for j,(tag,m) in enumerate([('Original',ref),('585 · Control',start),('589 · Prueba',cands[589][0]),('Rojo · Cambios',red)]):
  x=220*j
  cd.text((x+15,y+43),tag,font=font(19),fill='#38291f')
  q=m.crop(box); f=min(202/q.width,171/q.height)
  q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.NEAREST if j==3 else Image.Resampling.BICUBIC)
  crop.paste(q,(x+(220-q.width)//2,y+71+(171-q.height)//2))
crop.save('PIE_TRES_ZONAS_MATERIALES_MICRORRECORTES.png',optimize=True)
