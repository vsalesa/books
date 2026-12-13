"""Reproduce from prepared pie-correas staging directory; reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
source=Image.fromarray(B)
# Hand anchors in the near leather face of A, on the 452 control.
# This is a material experiment, not a reconstruction of shape or stitches.
left=np.interp(Y,[296,309,326,340,355,369],[1045,1050,1055,1057,1057,1055])
right=np.interp(Y,[296,309,326,340,355,369],[1082,1089,1097,1102,1107,1110])
u=(X-left)/np.maximum(1,right-left)
floor=(Y>=297)&(Y<=368)&(u>.12)&(u<.91)
gate=smooth((Y-297)/10)*smooth((368-Y)/10)*smooth((u-.12)/.12)*smooth((.91-u)/.12)*floor
roll=(22*np.exp(-.5*((u-.36-.08*np.sin(Y/12))/.17)**2)
      -12*np.exp(-.5*((u-.74)/.22)**2))*gate
# Larger non-periodic patches convey uneven worn finish. Within each one the
# adjacent highlight and shadow share an orientation instead of being noise.
pockets=[(1063,313,3.8,7.8,24),(1076,323,4.8,7.5,26),(1069,337,3.7,6.6,24),
         (1082,347,5.6,6.1,18),(1078,355,3.8,5.3,17),(1088,331,3.8,5.3,12)]
rubs=np.zeros_like(X,dtype=float)
for xp,yp,rx,ry,v in pockets:
 rubs+=v*(g(xp,yp,rx,ry,-.35)-.68*g(xp+2.7,yp+1.6,rx*.83,ry*.87,-.35))
rubs*=gate
rng=np.random.default_rng(1500)
fibers=np.zeros_like(X,dtype=float)
for xp,yp,rx,ry,v in pockets:
 for _ in range(10):
  xx=xp+rng.normal(0,rx*.6);yy=yp+rng.normal(0,ry*.64)
  fibers+=rng.uniform(4.5,12)*(g(xx,yy,.55,rng.uniform(1,2.7),-.64)-.65*g(xx+.9,yy+.4,.66,1.3,-.64))
fibers*=gate
patches=[roll, .7*roll+rubs, .81*roll+1.18*rubs+fibers]
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in enumerate(patches,497):
 f=np.uint8(np.clip(np.rint(B.astype(float)+p[...,None]),0,255))
 assert np.array_equal(f[~floor],B[~floor])
 assert np.any(f!=B)
 print(i,int(np.count_nonzero(np.any(f!=B,axis=-1))))
 results.append((str(i),Image.fromarray(f)))
panel=Image.new('RGB',(1260,988),'#f2ebe1')
D=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19)
crop=(1027,288,1116,389);foot=(876,175,1310,434)
for i,(label,m) in enumerate(results):
 x=(i%3)*420+12;y=(i//3)*494+5
 D.text((x,y),label,font=font,fill='#38291f')
 panel.paste(m.crop(crop).resize((194,220)),(x,y+27))
 panel.paste(Image.blend(aligned,m,.5).crop(crop).resize((136,154)),(x+216,y+27))
 D.text((x+222,y+184),'50 %',font=font,fill='#38291f')
 panel.paste(m.crop(foot).resize((350,209)),(x,y+268))
panel.save('PIE_CORREA_A_LUZ_ROCE_CLAROS_COTEJO.jpg',quality=90,optimize=True)
