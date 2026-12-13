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
# Follow the toe-side border in study coordinates. Draw spaced tuck points
# with the exposed portion parallel to the local turn, not independent dots.
lat=lambda yy: float(left[int(round(yy)),0])
box=(1045,347,1090,397); scale=8
def layer(style):
 w,h=box[2]-box[0],box[3]-box[1]
 can=Image.new('RGBA',(w*scale,h*scale)); D=ImageDraw.Draw(can)
 def pt(p):
  return (round((p[0]-box[0])*scale),round((p[1]-box[1])*scale))
 def line(ps,col,d):
  D.line([pt(p) for p in ps],fill=col,width=max(1,round(scale*d)),joint='curve')
 for i,(y,l,side) in enumerate([(359.9,3.8,1),(365.3,4.7,1),(372,3.8,-1),(380.4,4.8,1),(387.5,4.0,-1)]):
  a=3.0+(i%3)*.65
  if style==1: a-=.8
  if style==2: l*=1.33
  seq=[(lat(y+t*l)+a+k*side,y+t*l) for t,k in [(0,0),(.24,.23),(.62,.81),(1,.65)]]
  line([(x+.47,yy+.63) for x,yy in seq],(48,39,32,158),1.25)
  line(seq,(112,96,81,210),1.25)
  stop=2 if i in (0,2,4) else 3
  line([(x-.14,yy-.20) for x,yy in seq[:stop+1]],(182,164,139,166),.88)
  for j,(x,yy) in enumerate([seq[0],seq[-1]]):
   u,v=pt((x,yy)); rr=(.56 if j else .44)*scale
   D.ellipse((round(u-rr),round(v-rr*.75),round(u+rr),round(v+rr*.75)),fill=(58,46,36,149))
 bits=np.array(can.resize((w,h),Image.Resampling.LANCZOS))
 bits[...,3]*=allowed[box[1]:box[3],box[0]:box[2]]
 return Image.fromarray(bits)
comp=[('Original / Reference',near_ref),('452',Image.fromarray(B))]
for i,j in enumerate(range(3),521):
 ft=layer(j); F=Image.fromarray(B); F.paste(ft,box[:2],ft)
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
panel.save('PIE_CORREA_A_GIRO_HILO_COTEJO.jpg',quality=91,optimize=True)
