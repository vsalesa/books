"""Reproduce from prepared pie-correas staging directory; reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.asarray(panels[3][1])
source=Image.fromarray(B)
# Hand anchors in the near leather face of A on control 452.
left=np.interp(Y,[296,309,326,340,355,369],[1045,1050,1055,1057,1057,1055])
right=np.interp(Y,[296,309,326,340,355,369],[1082,1089,1097,1102,1107,1110])
u=(X-left)/np.maximum(1,right-left)
floor=(Y>=297)&(Y<=368)&(u>.12)&(u<.91)
gate=smooth((Y-297)/8)*smooth((368-Y)/8)*smooth((u-.12)/.12)*smooth((.91-u)/.12)*floor
section=(slice(296,370),slice(1044,1112))
# Procedural uneven relief, not reference pixels. Remove the broad hard sheen
# from the layer: microrelief casts short shadow next to each light.
rng=np.random.default_rng(1530)
n=rng.normal(size=gate[section].shape)
m=gaussian_filter(n,(3.4,1.35)); micro=gaussian_filter(rng.normal(size=n.shape),(.89,.43))
m=m/np.std(m); micro=micro/np.std(micro)
vol=(m-np.roll(np.roll(m,1,axis=0),1,axis=1))
short=(micro-np.roll(np.roll(micro,1,axis=0),1,axis=1))
G=gate[section]; U=u[section]; Y0=Y[section]; X0=X[section]
density=(.31+.48*g(1071,325,9,16,-.37)[section]+.32*g(1088,348,9,13,.44)[section])
density*=smooth((U-.16)/.12)
low=(5-8*smooth((U-.63)/.27))*G
fine=(8.4*np.clip(short,-1.85,1.85))*density
coarse=14*(.62*np.clip(vol,-1.55,1.55)+.31*np.clip(m,-1.4,1.4))*density
# Gentle compression of the brighter points without painting a new stripe.
def patch(v):
 arr=np.zeros_like(X,dtype=float);arr[section]=v*G;return arr
patches=[patch(low+coarse),patch(low+coarse+fine),patch(low+1.35*coarse+1.13*fine)]
results=[('Original / Reference',aligned),('452 · Control',source)]
for i,p in enumerate(patches,500):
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
panel.save('PIE_CORREA_A_ASPEREZA_DOS_ESCALAS_COTEJO.jpg',quality=90,optimize=True)
