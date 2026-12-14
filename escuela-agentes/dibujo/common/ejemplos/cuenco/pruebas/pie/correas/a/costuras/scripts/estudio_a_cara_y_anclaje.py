"""Run from prepared pie-correas staging. Reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split(chr(10)+'panel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.array(panels[3][1])
right=oldright+.88*add
h=stitch-Y
# Repaint the middle of the face rather than laying a new bright rim on an edge.
u=(X-left)/np.maximum(1,right-left)
h=stitch-Y
face=(Y>=323)&(Y<=388)&(u>.16)&(u<.84)&(h>8)
inner=(Y>=334)&(Y<=389)&(u>.045)&(u<.145)&(h>5)
outer=(Y>=335)&(Y<=386)&(u>.865)&(u<.955)&(h>5)
assert not ((face & inner)|(face & outer)|(inner & outer)).any()
w=face*smooth((Y-323)/10)*smooth((388-Y)/8)*smooth((u-.16)/.14)*smooth((.84-u)/.12)*smooth((h-8)/7)
def form(y,dy,c,dk,sl):
 return np.exp(-.5*((Y-y)/dy)**2-.5*((u-c-sl*(Y-y))/dk)**2)
# Three irregular planes, not a row of parallel scratches.
planes=32*form(341,10,.35,.15,.003)-17*form(352,14,.68,.17,-.001)+27*form(367,8,.49,.135,-.005)-13*form(374,9,.63,.11,.004)+13*form(380,4,.34,.16,.002)
grain=(np.sin(X*.98+Y*1.41)+.55*np.cos(X*2.35-Y*1.1))*1.65
leather=(planes+grain)*w
thread=np.zeros_like(Y,dtype=float)
inner_hits=[(340,4.6,2.1,1.35,13),(348,4.2,2.35,1.65,19),(354,4.35,2.22,1.5,17),(363,4.1,2.15,1.55,20),(372,3.8,2.25,1.35,17),(380,4.6,2.3,1.5,15)]
outer_hits=[(342,4.3,2.1,1.5,12),(353,4.4,2.3,1.6,16),(361,4.3,2.1,1.32,14),(372,3.9,2.2,1.5,13)]
for mask,k,hits in [(inner,X-left,inner_hits),(outer,right-X,outer_hits)]:
 for y,c,span,wide,amp in hits:
  t=(Y-y)/span
  # Figure eight is avoided: one dark entry, one tapered highlight on the thread face.
  spine=c+.53*t+.40*t*t
  stitch_face=amp*np.exp(-.5*t*t-.5*((k-spine)/(.68*wide))**2)
  hole=17*np.exp(-.5*((Y-y+1.75)/.8)**2-.5*((k-c+.3)/.93)**2)
  cast=6*np.exp(-.5*t*t-.5*((k-spine-1.10)/.74)**2)
  thread+=mask*(stitch_face-hole-cast)
# Two isolated fibers emerge from existing anchors; do not extend outside leather.
for y,k0,s in [(367,4.8,.40),(381,4.5,-.35)]:
 f=X-left-k0-s*(Y-y); thread+=inner*10*np.exp(-.5*((Y-y)/2.0)**2-.5*(f/.52)**2)
base=Image.fromarray(B)
comp=[('Original / Reference',near_ref),('452',base)]
red=Image.new('RGB',(1260,391),'#f4ede3')
rd=ImageDraw.Draw(red)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
crop=(1024,319,1130,410)
foot=(876,175,1310,434)
for j,(i,label,value,allowed) in enumerate([(581,'Cuero / Leather',leather,face),(582,'Cosido / Stitching',thread,inner|outer),(583,'Juntos / Combined',leather+thread,face|inner|outer)]):
 f=np.uint8(np.clip(np.rint(B.astype(float)+value[...,None]),0,255))
 diff=np.any(f!=B,axis=-1)
 assert np.array_equal(f[~allowed],B[~allowed]) and diff.any()
 print(i,int(diff.sum()),int((diff&face).sum()),int((diff&inner).sum()),int((diff&outer).sum()))
 comp.append((str(i),Image.fromarray(f)))
 m=Image.fromarray(np.uint8(diff)*255)
 tinted=Image.composite(Image.new('RGB',base.size,'#d32130'),base,m)
 x=10+420*j
 rd.text((x+10,9),f'{i} · {label} vs 452',font=font,fill='#38291f')
 red.paste(tinted.crop(crop).resize((151,130),Image.Resampling.NEAREST),(x+10,36))
 rd.text((x+175,65),f'{int(diff.sum())} px',font=font,fill='#a30b17')
 red.paste(tinted.crop(foot).resize((344,205),Image.Resampling.NEAREST),(x+10,175))
red.save('PIE_CORREA_A_CARA_Y_ANCLAJE_CAMBIOS.png',optimize=True)
panel=Image.new('RGB',(1260,810),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(comp):
    x,y=i%3*420+10,i//3*405+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near_ref,m,.5)]):
        panel.paste(q.crop((1024,319,1130,410)).resize((151,130)),(x+10+j*168,y+45))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((344,205)),(x+10,y+194))
panel.save('PIE_CORREA_A_CARA_Y_ANCLAJE_COTEJO.jpg',quality=91,optimize=True)
