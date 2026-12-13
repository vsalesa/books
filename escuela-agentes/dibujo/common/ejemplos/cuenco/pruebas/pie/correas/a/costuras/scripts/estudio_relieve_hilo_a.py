"""Run from prepared pie-correas staging. Reference is diagnostic only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split(chr(10)+'panel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
B=np.array(panels[3][1])
right=oldright+.88*add
h=stitch-Y
allowed=(Y>=359)&(Y<=394)&(X>left+.65)&(X<right-2)&(h>1.5)
# Keep the leather and silhouette fixed. Change the bridge's relief, not
# global contrast; keep two ends buried and vary highlight length by stitch.
groups=[
 [(1064.7,366.1),(1065.8,366.0),(1067.0,367.2),(1067.6,369.3)],
 [(1062.9,376.5),(1064.2,376.4),(1065.8,378.0),(1066.7,381.0)],
 [(1058.7,385.3),(1059.5,384.9),(1061.25,385.9),(1061.7,387.9)]]
box=(1049,360,1078,397); scale=8
def layer(thick,shadow,lit):
 w,h=box[2]-box[0],box[3]-box[1]
 can=Image.new('RGBA',(w*scale,h*scale));D=ImageDraw.Draw(can)
 def pt(p,dx=0.,dy=0.):
  return (round((p[0]-box[0]+dx)*scale),round((p[1]-box[1]+dy)*scale))
 def line(ps,col,d,dx=0.,dy=0.):
  D.line([pt(p,dx,dy) for p in ps],fill=col,width=max(1,round(scale*d)),joint='curve')
 for i,seq in enumerate(groups):
  m=[1,.94,.78][i]; a,c,n,z=seq
  for p,sy in [(a,.46),(z,.53)]:
   x,y=pt(p); rr=.53*m*scale
   D.ellipse((round(x-rr),round(y-sy*scale),round(x+rr),round(y+sy*scale)),fill=(48,39,33,160))
  line(seq[1:],(53,42,33,160),1.0*m,.54*shadow,.79*shadow)
  line(seq,(112,94,77,215),thick*m)
  line(seq[1:3],(185,168,143,lit),thick*.63*m,-.17,-.16)
  if i==1:
   line([n,z],(121,105,87,178),.51*m,-.14,-.2)
 bits=np.array(can.resize((w,h),Image.Resampling.LANCZOS))
 bits[...,3]*=allowed[box[1]:box[3],box[0]:box[2]]
 return Image.fromarray(bits)
comp=[('Original / Reference',near_ref),('452',Image.fromarray(B))]
for i,(t,s,l) in enumerate([(1.0,.8,184),(1.4,1.05,192),(1.72,1.2,212)],518):
 ft=layer(t,s,l);F=Image.fromarray(B);F.paste(ft,box[:2],ft)
 q=np.asarray(F);diff=np.any(q!=B,axis=-1)
 assert diff.any() and not diff[~allowed].any()
 print(i,int(diff.sum()));comp.append((str(i),F))
panel=Image.new('RGB',(1260,810),'#f4ede3')
d=ImageDraw.Draw(panel);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(label,m) in enumerate(comp):
    x,y=i%3*420+10,i//3*405+3
    d.text((x,y),label,font=font,fill='#38291f')
    for j,q in enumerate([m,Image.blend(near_ref,m,.5)]):
        panel.paste(q.crop((1024,319,1130,410)).resize((151,130)),(x+10+j*168,y+45))
    q=aligned if i==0 else m
    panel.paste(q.crop((876,175,1310,434)).resize((344,205)),(x+10,y+194))
panel.save('PIE_CORREA_A_RELIEVE_HILO_COTEJO.jpg',quality=91,optimize=True)
