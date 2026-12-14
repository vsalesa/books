"""Study against 589. Execute with prepared pie-correas staging plus the six preceding scripts."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(9))
g={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split(chr(10)+'variants={}')[0],g)
globals().update({k:v for k,v in g.items() if not k.startswith('__')})
# Medium-scale scars are bounded by the turn of the leather, not the rectangular
# support mask. On A pass the transition onto the shoulder at a low opacity;
# retain the dark turn and use grain only around drawn abrasion groups.
face_A=(Y>300)&(Y<390)&(u>.155)&(u<.852)&(h>6.7)&~edges
fa=face_A*smooth((Y-300)/13)*smooth((390-Y)/8)*smooth((u-.155)/.16)*smooth((.852-u)/.13)*smooth((h-6.7)/7)
def broad(cv,cx,vy,vx,sl=.0):
    return np.exp(-.5*((Y-cv)/vy)**2-.5*((u-cx-sl*(Y-cv))/vx)**2)
across_A=fa*(22*broad(340,.44,31,.205,.003)-14*broad(347,.65,23,.16,-.002)+13*broad(312,.37,11,.16,.008))
# B includes a wide middle farther away from the crossover and narrows toward its seat.
xx=[1103,1116,1128,1142,1154,1164,1174,1181,1186,1191,1196]
bhi=np.interp(X,xx,[285,286,287,292,300,309,318,328,335,342,350])
blo=np.interp(X,xx,[312,312,314,317,320,327,337,349,352,355,356])
spanb=np.maximum(1,blo-bhi)
bq=(Y-bhi)/spanb
face_B=(X>1103)&(X<1196)&(bq>.15)&(bq<.84)&(X>right+5.0)&~edges
fb=face_B*smooth((X-1103)/10)*smooth((1196-X)/7)*smooth((bq-.15)/.19)*smooth((.84-bq)/.16)
profile=smooth((X-1104)/21)*(1-.59*smooth((X-1152)/40))
across_B=fb*profile*(24*np.exp(-.5*((bq-.32)/.21)**2)-12*np.exp(-.5*((bq-.72)/.18)**2))
# Cast short tapered tool marks that have a broad shoulder and a very shallow
# dark companion. Spread and side change, so the turn has lost edges.
rbA=np.zeros_like(Y,dtype=float); rbB=np.zeros_like(Y,dtype=float)
for yy,uu,ll,ss,sk,k in [
 (310,.38,5.9,.033,.024,12),(319,.40,7.2,.044,.014,17),(328,.39,4.0,.052,-.015,21),
 (335,.49,9.3,.048,-.008,20),(340,.42,5.1,.050,.025,23),(347,.57,8.8,.051,-.017,21),
 (356,.54,7.8,.037,.018,23),(363,.59,3.8,.028,-.03,14),(367,.55,6.1,.035,.021,19),
 (374,.48,5.1,.042,.016,17),(381,.58,4.0,.039,-.012,15)]:
 rbA+=k*broad(yy,uu,ll,ss,sk)-.54*k*broad(yy+.76,uu+.029,ll*.88,ss*.72,sk)
for xu,vv,ll,ss,sk,k in [(1114,.40,5,.065,.016,14),(1128,.37,8,.071,-.011,18),
 (1143,.38,6,.067,.017,17),(1154,.37,7,.065,-.010,21),(1162,.46,5.3,.057,.024,16),
 (1172,.43,4.4,.066,-.047,15),(1183,.49,3.4,.053,.038,13)]:
 def bmark(dx,dv,wx,wv):
  return np.exp(-.5*((X-xu-dx)/wx)**2-.5*((bq-vv-dv-sk*(X-xu-dx))/wv)**2)
 rbB+=k*bmark(0,0,ll,ss)-.47*k*bmark(1,.09,ll*.91,ss*.84)
# Limit pore relief where the slopes of the tonal masses already carry volume.
# A grain below 12 luma steps is a test of material, not the shape change.
roughA=fa*(5.2*np.clip(pa,-2.1,2.1)+2.2*np.clip(ga,-1.7,1.7))*(.48+.52*smooth(np.abs(rbA)/12))
roughB=fb*(4.7*np.clip(pb,-2.1,2.1)+2.2*np.clip(gb,-1.7,1.7))*(.58+.42*smooth(np.abs(rbB)/12))
assert not (face_A&face_B).any()
variants={}
for num,m1,m2,m3 in [(608,1.05,.8,0),(609,1,.95,1),(610,.79,.78,.6)]:
 delta=m1*(across_A+across_B)+m2*(fa*rbA+fb*rbB)+m3*(roughA+roughB)
 f=np.uint8(np.clip(np.rint(prev589.astype(float)+delta[...,None]),0,255))
 ch=np.any(f!=prev589,axis=-1)
 assert ch.any() and not (ch&~(face_A|face_B)).any() and not (ch&edges).any()
 print(num,int((ch&face_A).sum()),int((ch&face_B).sum()),flush=True)
 variants[num]=(Image.fromarray(f),ch)
areas=[('Cara A / A face',(1020,297,1131,405),near_ref),('Cara B / B face',(1099,281,1203,362),aligned)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=int(sys.argv[4]) if len(sys.argv)>4 else 609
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
 refined=np.uint8(face_A if i==0 else face_B)*255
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
panel.save('PIE_DESGASTE_CURVATURA_COTEJO.jpg',quality=91,optimize=True)
mobile.save('PIE_DESGASTE_CURVATURA_MICRORRECORTES.png',optimize=True)
rdp.save('PIE_DESGASTE_CURVATURA_CAMBIOS.png',optimize=True)
