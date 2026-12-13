"""Reproduce from prepared pie-correas staging directory; reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
source=Image.fromarray(B)
# Hand anchors for the visible B face immediately after it emerges from A.
# The hidden portion is not drawn. A is fixed plus a safety margin.
ax=np.interp(Y,[283,288,295,301,307,312],[1076.5,1080,1084.5,1087.8,1090.9,1093.6])
top=np.interp(X,[1078,1090,1106,1124,1145],[284.8,283.2,283.7,286.1,291.7])
bottom=np.interp(X,[1078,1097,1117,1136,1145],[306,310.4,312,315.2,318])
d=X-ax
across=(Y-top)/np.maximum(1,bottom-top)
floor=(X>=1079)&(X<1132)&(d>=1.8)&(Y>top+1.1)&(Y<bottom-1.6)
fade=floor*smooth((Y-top-1.1)/3.3)*smooth((bottom-Y-1.6)/2.6)
fade*=smooth((d-1.8)/1.9)*smooth((1132-X)/12)
contact=-25*np.exp(-np.maximum(d-2,0)/7)*fade
face=12*np.exp(-.5*((d-14)/9)**2)*np.exp(-.5*((across-.47)/.24)**2)*fade
under=-9*np.exp(-.5*((across-.82)/.12)**2)*smooth((d-5)/10)*fade
patches=[contact,face+under,.82*contact+face+.7*under]
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in enumerate(patches,503):
 f=np.uint8(np.clip(np.rint(B.astype(float)+p[...,None]),0,255))
 assert np.array_equal(f[~floor],B[~floor])
 assert np.any(f!=B)
 print(i,int(np.count_nonzero(np.any(f!=B,axis=-1))))
 results.append((str(i),Image.fromarray(f)))
panel=Image.new('RGB',(1260,840),'#f2ebe1')
D=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
crop=(1067,278,1148,321);foot=(876,175,1310,434)
for i,(label,m) in enumerate(results):
 x=(i%3)*420+12;y=(i//3)*420+5
 D.text((x,y),label,font=font,fill='#38291f')
 panel.paste(m.crop(crop).resize((194,103)),(x,y+58))
 panel.paste(Image.blend(aligned,m,.5).crop(crop).resize((136,72)),(x+216,y+58))
 D.text((x+222,y+137),'50 %',font=font,fill='#38291f')
 panel.paste(m.crop(foot).resize((350,209)),(x,y+195))
panel.save('PIE_CORREA_B_SALIDA_OCLUSION_COTEJO.jpg',quality=90,optimize=True)
