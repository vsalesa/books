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
width=np.maximum(1,oldR-oldL)
u=(X-oldL)/width
zone=(Y>=325)&(gap>1)&(u>.06)&(u<.95)
t=zone*smooth((Y-325)/6)*smooth((gap-1)/2.0)*smooth((u-.06)/.15)*smooth((.95-u)/.15)
bs=B.astype(float)
pan=[('Original / Reference',aligned),('452',source)]
# Follow the turn of the face with a broad, skewed shoulder rather than a light edge.
face=np.exp(-.5*((u-.64+.016*(Y-334))/.27)**2)*np.exp(-.5*((gap-11)/6.7)**2)
contact=np.exp(-.5*((gap-4)/2.8)**2)*np.exp(-.5*((u-.46)/.33)**2)
flank=np.exp(-.5*((u-.27)/.19)**2)*np.exp(-.5*((gap-12)/7.0)**2)
for i,v in [(554,23*face),(555,22*face-9*contact),(556,25*face-8*contact+9*flank)]:
 z=np.uint8(np.clip(np.rint(bs+(v*t)[...,None]),0,255))
 assert np.array_equal(z[~zone],B[~zone]) and np.any(z!=B)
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
panel.save('PIE_CORREA_B_GIRO_TONAL_COTEJO.jpg',quality=91,optimize=True)
