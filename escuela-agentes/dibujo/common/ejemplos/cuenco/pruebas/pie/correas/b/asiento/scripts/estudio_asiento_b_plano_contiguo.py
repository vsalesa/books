"""Reproduce in prepared pie-correas staging. Reference pixels are only for display."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
source=panels[3][1]; B=np.asarray(source)
yc=[310,317,326,337,346,352,355]
oldL=np.interp(Y,yc,[1151,1157,1166,1174,1180,1185,1188])
oldR=np.interp(Y,yc,[1162,1169,1177,1185,1190,1192,1191])
sole=353.8-.22*(X-1188)
# Hold the 452 outline; distinguish the exposed face from the shadow at its seat.
gap=sole-Y
# Redraw only the nearby receiving surface; the leather and stitch layer are fixed.
dL=oldL-X
dR=X-oldR
safe=(Y>328)&(gap>3.5)&(gap<22)
near=safe&(dL>1)&(dL<15)
far=safe&(dR>1)&(dR<17)
tn=near*smooth((Y-328)/6)*smooth((gap-3.5)/2)*smooth((dL-1)/2)*smooth((15-dL)/6)
tf=far*smooth((Y-328)/6)*smooth((gap-3.5)/2)*smooth((dR-1)/2)*smooth((17-dR)/6)
# Keep a short attached wedge beside the join that fades asymmetrically into the footbed.
wedge=tn*np.exp(-.5*((dL-3.2-.15*(gap-7))/(1.4+.22*np.maximum(gap,0)))**2)*np.exp(-.5*((gap-7)/5.5)**2)
bounce=tf*np.exp(-.5*((dR-5.8)/4.3)**2)*np.exp(-.5*((gap-9)/5.9)**2)
valley=tf*np.exp(-.5*((dR-3)/2.8)**2)*np.exp(-.5*((gap-7)/5.6)**2)
bs=B.astype(float)
pan=[('Original / Reference',aligned),('452',source)]
for i,v in [(557,-19*wedge),(558,-15*wedge+14*bounce),(559,-17*wedge+13*bounce-8*valley)]:
 z=np.uint8(np.clip(np.rint(bs+v[...,None]),0,255))
 assert np.array_equal(z[~(near|far)],B[~(near|far)]) and np.any(z!=B)
 print(i,int(np.count_nonzero(np.any(z!=B,axis=-1))))
 pan.append((str(i),Image.fromarray(z)))

panel=Image.new('RGB',(1260,810),'#f2ebe1');d=ImageDraw.Draw(panel)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
crop=(1135,303,1213,371); foot=(876,175,1310,434)
for i,(l,m) in enumerate(pan):
 x=420*(i%3)+10;y=405*(i//3)
 d.text((x,y+8),l,font=font,fill='#38291f')
 panel.paste(m.crop(crop).resize((160,139)),(x,y+48))
 panel.paste(Image.blend(aligned,m,.5).crop(crop).resize((145,126)),(x+185,y+48))
 d.text((x+220,y+177),'50 %',font=font,fill='#38291f')
 panel.paste(m.crop(foot).resize((344,205)),(x,y+196))
panel.save('PIE_CORREA_B_PLANO_CONTIGUO_COTEJO.jpg',quality=91,optimize=True)
