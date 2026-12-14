"""Run from prepared pie-correas staging. Reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split(chr(10)+'panel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.array(panels[3][1])
right=oldright+.88*add
h=stitch-Y
# Hold the outline and stitching. Model a rolled leather shoulder only.
k=X-left
allowed=(Y>=333)&(Y<=389)&(k>1.8)&(k<13.8)&(X<right-8)&(h>4.5)
w=allowed*smooth((Y-333)/9)*smooth((389-Y)/6)*smooth((k-1.8)/2.3)*smooth((13.8-k)/3)*smooth((h-4.5)/4)
def form(y,dy,c,dk,sl):
 return np.exp(-.5*((Y-y)/dy)**2-.5*((k-c-sl*(Y-y))/dk)**2)
lobe=form(359,10,6.8,2.4,.05)
low=form(357,12,10.3,1.9,-.04)
turn=form(378,6,5.6,2.1,-.05)
neck=form(368,5.4,6.3,2.65,.03)
comp=[('Original / Reference',near_ref),('452',Image.fromarray(B))]
for i,v in [(569,20*lobe-9*low),(570,18*lobe-10*low+17*turn-7*neck),(571,24*lobe-12*low+21*turn-11*neck)]:
 f=np.uint8(np.clip(np.rint(B.astype(float)+(w*v)[...,None]),0,255))
 assert np.array_equal(f[~allowed],B[~allowed]) and np.any(f!=B)
 print(i,int(np.count_nonzero(np.any(f!=B,axis=-1))))
 comp.append((str(i),Image.fromarray(f)))

panel=Image.new('RGB',(1260,810),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(comp):
    x,y=i%3*420+10,i//3*405+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near_ref,m,.5)]):
        panel.paste(q.crop((1024,319,1130,410)).resize((151,130)),(x+10+j*168,y+45))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((344,205)),(x+10,y+194))
panel.save('PIE_CORREA_A_CUERO_BAJO_COSTURA_COTEJO.jpg',quality=91,optimize=True)
