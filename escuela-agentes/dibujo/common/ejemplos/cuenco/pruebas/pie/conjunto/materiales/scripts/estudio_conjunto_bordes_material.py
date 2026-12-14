"""Use pie-correas staging plus prior face, tonal and three-zone scripts as args 4/5/6."""
from pathlib import Path
import sys
up=Path(sys.argv.pop(6))
ns={'__file__':str(up.resolve()),'__name__':'__main__'}
exec(up.read_text().split('cands={}')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
prev589=np.uint8(np.clip(np.rint(prev585.astype(float)+(a+leather+bed+sole)[...,None]),0,255))
start=Image.fromarray(prev589)
# Paint short uneven transitions across the existing strip, not another strip on it.
# Heel: leave the leather rim and existing upper stitches alone. Remove the bright
# track where it crosses the footbed, and reconnect with the two receiving planes.
heel_bridge=(X>=1244)&(X<=1282)&(off>-2.4)&(off<2.1)
gate=heel_bridge*smooth((off+2.4)/1.2)*smooth((2.1-off)/1.2)*smooth((X-1244)/5)*smooth((1282-X)/5)
seg=np.interp(X,[1244,1250,1255,1259,1264,1270,1275,1282],[0,.81,.95,.18,.38,1,.65,0])
heel_fix=-32*gate*seg + .48*leather*np.exp(-.5*((Y-310)/5.5)**2)
# Sole: take the local color from the vertical faces already in the control. Alternate
# which relief edge is lost; do not make a new repeating row of marks.
from scipy.ndimage import map_coordinates
base=prev589.astype(float)
def tap(depth):
    return np.stack([map_coordinates(base[...,k],(s+depth,X),order=1,mode='nearest') for k in range(3)],axis=-1)
d_lo=np.interp(X,[911,926,937,949,962,972,991,1005,1018,1027,1038,1048],[10.4,11.4,12.7,10.6,11.2,12.8,11.1,10.8,12.9,10.9,12.1,11.9])
d_hi=np.interp(X,[911,936,950,960,976,992,1013,1034,1048],[14.4,15.2,14.4,15.7,14.2,15.5,14.6,15.4,14.9])
blend=smooth((t-d_lo)/np.maximum(1,d_hi-d_lo))[...,None]
planes=tap(d_lo)*(1-blend)+tap(d_hi)*blend
sole_delta=(planes-base)
def flake2(cx,y,length,height,slope):
 return np.exp(-.5*((X-cx)/length)**2-.5*((t-y-slope*(X-cx))/height)**2)
# Uneven short chips, a dark cross-section and its edge reflection, separated in depth.
texture=np.zeros_like(Y,dtype=float)
for cx,depth,ll,wid,sl,k in [(929,12.9,6.6,.8,-.085,20),(948,13.2,7.7,.74,.12,18),(969,12.9,4.6,.65,-.13,18),(992,12.9,7.4,.78,.04,22),(1014,11.9,6.4,.83,.09,15),(1036,13.3,4.0,.62,-.09,19)]:
    texture += k*flake2(cx,depth,ll,wid,sl)-.72*k*flake2(cx+1,depth+1.6,ll*.87,wid*1.14,sl)
# A: suppress the brightest spine in patches with different edge hardness. Return
# a small amount of value to the sloping part of the face so it doesn't go flat.
edge=np.clip(shape,0,1)
a_fix=edge*(-29*form(339,8,.49,.20,.010)+18*form(336,8,.68,.115,.008)
    -23*form(359,5,.53,.23,-.025)+17*form(362,5,.40,.12,.021)
    -27*form(379,4.8,.52,.17,.025)+13*form(377,6.4,.66,.095,.006))
regions=(A,heel_bridge|D,S)
assert not ((regions[0]&regions[1])|(regions[1]&regions[2])|(regions[0]&regions[2])).any()
variants={}
for n,Aweight,Hweight,Mix,Fib in [(590,0,1,.82,.62),(591,.92,1,.82,.96),(592,.82,1.3,1,1.12)]:
 delta=sole_delta*(protect*Mix)[...,None]+(texture*protect*Fib+heel_fix*Hweight+a_fix*Aweight)[...,None]
 f=np.uint8(np.clip(np.rint(base+delta),0,255))
 changed=np.any(f!=prev589,axis=-1)
 assert not (changed&~(A|heel_bridge|D|S)).any()
 assert np.array_equal(f[inner|outer],prev589[inner|outer])
 print(n,[int((changed&k).sum()) for k in regions])
 variants[n]=(Image.fromarray(f),changed)
x0,x1=complex(1222,341),complex(1286,325)
y0,y1=complex(1224,346),complex(1290,333)
z=(y1-y0)/(x1-x0); p=y0-z*x0
heel_ref=aligned.transform(aligned.size,Image.Transform.AFFINE,(z.real,-z.imag,p.real,z.imag,z.real,p.imag),resample=Image.Resampling.BICUBIC)
areas=[('Empeine / Instep',(1024,303,1130,410),near_ref),('Talón / Heel',(1203,282,1307,362),heel_ref),('Suela / Sole',(910,390,1049,433),aligned)]
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
best=591
red=Image.composite(Image.new('RGB',start.size,'#d32130'),start,Image.fromarray(np.uint8(variants[best][1])*255))
panel=Image.new('RGB',(1260,903),'#f4ede3')
d=ImageDraw.Draw(panel)
for i,(label,m) in enumerate([('Original',aligned),('589',start)]+[(str(n),x[0]) for n,x in variants.items()]):
 x,y=i%3*420+10,i//3*250+5
 d.text((x+10,y),label,font=font(18),fill='#38291f')
 panel.paste(m.crop(foot).resize((372,222)),(x+10,y+21))
for i,(label,box,ref) in enumerate(areas):
 x=i*420
 d.text((x+15,514),label,font=font(20),fill='#38291f')
 for j,(tag,m) in enumerate([('Original',ref),('589',start),('591',variants[best][0]),('50 %',Image.blend(ref,variants[best][0],.5))]):
  xx=x+j%2*207; yy=551+j//2*171
  d.text((xx+15,yy),tag,font=font(18),fill='#38291f')
  q=m.crop(box); f=min(182/q.width,142/q.height)
  q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.LANCZOS)
  panel.paste(q,(xx+(207-q.width)//2,yy+22+(142-q.height)//2))
panel.save('PIE_BORDES_MATERIAL_COTEJO.jpg',quality=90,optimize=True)
mobile=Image.new('RGB',(880,747),'#f4ede3')
draw=ImageDraw.Draw(mobile)
for i,(label,box,ref) in enumerate(areas):
 y=i*249
 draw.text((16,y+11),label.split(' / ')[0],font=font(22),fill='#38291f')
 for j,(tag,m) in enumerate([('Original',ref),('589 · Anterior',start),('591 · Prueba',variants[best][0]),('Rojo · Cambios',red)]):
  x=220*j
  draw.text((x+15,y+43),tag,font=font(19),fill='#38291f')
  q=m.crop(box); f=min(202/q.width,171/q.height)
  q=q.resize((round(q.width*f),round(q.height*f)),Image.Resampling.NEAREST if j==3 else Image.Resampling.BICUBIC)
  mobile.paste(q,(x+(220-q.width)//2,y+71+(171-q.height)//2))
mobile.save('PIE_BORDES_MATERIAL_MICRORRECORTES.png',optimize=True)
redpanel=Image.new('RGB',(1000,470),'#f4ede3')
rd=ImageDraw.Draw(redpanel)
rd.text((20,12),'591 vs 589 · cambios / changed pixels',font=font(23),fill='#802627')
for i,(label,box,ref) in enumerate(areas):
 x=i*333
 rd.text((x+20,50),label,font=font(19),fill='#38291f')
 q=red.crop(box)
 q=q.resize((round(q.width*1.6),round(q.height*1.6)),Image.Resampling.NEAREST)
 redpanel.paste(q,(x+(333-q.width)//2,77+(170-q.height)//2))
redpanel.paste(red.crop(foot).resize((358,214),Image.Resampling.NEAREST),(321,248))
redpanel.save('PIE_BORDES_MATERIAL_CAMBIOS.png',optimize=True)
