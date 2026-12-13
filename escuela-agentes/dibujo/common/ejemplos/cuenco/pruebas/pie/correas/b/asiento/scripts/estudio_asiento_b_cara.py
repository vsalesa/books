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
zone=(X>=1148)&(X<1205)&(Y>309)&(Y<354)&(Y<sole)
C=np.median(B[321:327,1167:1170],axis=(0,1))
pan=[('Original / Reference',aligned),('452',source)]
k=smooth((Y-317)/22)
for i,(near,far) in enumerate([(1.6,4.7),(3.8,5.3),(3.4,8.0)],509):
 left=oldL-near*k; right=oldR+far*k
 u=(X-left)/np.maximum(1,right-left)
 opacity=zone*smooth((Y-309)/10)*smooth((X-left+.55)/2.3)*smooth((right-X+.25)/2.2)*smooth((sole-Y)/1.15)
 # Model face and narrow edge in a single stroke layer, over the earlier edge.
 relief=9*np.exp(-.5*((u-.64)/.30)**2)-11*np.exp(-.5*((u-.11)/.11)**2)
 contact=-13*np.exp(-np.maximum(0,sole-Y)/2.4)*smooth((Y-338)/11)
 paint=C[None,None,:]+(relief+contact+.7*grain-8*smooth((Y-330)/18))[...,None]
 z=np.uint8(np.clip(np.rint(B*(1-opacity[...,None])+paint*opacity[...,None]),0,255))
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
panel.save('PIE_CORREA_B_CARA_CONTINUA_COTEJO.jpg',quality=91,optimize=True)
