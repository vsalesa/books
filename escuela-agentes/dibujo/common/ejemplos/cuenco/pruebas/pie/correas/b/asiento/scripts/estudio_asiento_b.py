"""Reproduce from pie-correas staging. Reference participates only in the comparison."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
source=panels[3][1]; B=np.asarray(source)
left=np.interp(Y,[314,326,337,346,351,355],[1158,1168,1177,1181,1185,1188])
edge=np.interp(Y,[314,326,337,346,351,355],[1167,1178,1185,1190,1192,1191])
sole=353.8-.22*(X-1188)
allowed=(X>=1158)&(X<1205)&(Y>315)&(Y<354)&(Y<sole)&(X>left)
# Separate coverage from tone: held leather colours, copied only from the painted study.
rgb=np.median(B[327:332,1173:1175],axis=(0,1))
results=[('Original / Reference',aligned),('452',source)]
for i,spread in enumerate([4.5,8,11],506):
 width=spread*smooth((Y-317)/24)
 a=allowed*smooth((X-left)/4)*smooth((edge+width-X)/2)*smooth((sole-Y)/2)*smooth((Y-315)/11)
 p=(X-left)/np.maximum(edge+width-left,1)
 paint=rgb[None,None,:]+(6-10*p-8*smooth((Y-339)/13)+.6*grain)[...,None]
 f=np.uint8(np.clip(np.rint(B*(1-a[...,None])+paint*a[...,None]),0,255))
 assert np.array_equal(f[~allowed],B[~allowed])
 assert np.any(f!=B)
 print(i,int(np.count_nonzero(np.any(f!=B,axis=-1))))
 results.append((str(i),Image.fromarray(f)))
panel=Image.new('RGB',(1260,810),'#f2ebe1');d=ImageDraw.Draw(panel)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
crop=(1135,303,1213,371); foot=(876,175,1310,434)
for i,(l,m) in enumerate(results):
 x=420*(i%3)+10;y=405*(i//3)
 d.text((x,y+8),l,font=font,fill='#38291f')
 panel.paste(m.crop(crop).resize((160,139)),(x,y+48))
 panel.paste(Image.blend(aligned,m,.5).crop(crop).resize((145,126)),(x+185,y+48))
 d.text((x+220,y+177),'50 %',font=font,fill='#38291f')
 panel.paste(m.crop(foot).resize((344,205)),(x,y+196))
panel.save('PIE_CORREA_B_REMATE_COTEJO.jpg',quality=91,optimize=True)
