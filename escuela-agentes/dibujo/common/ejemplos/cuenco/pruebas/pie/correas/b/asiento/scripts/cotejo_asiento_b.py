from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
control=panels[3][1]
panel=Image.new('RGB',(1260,690),'#f2ebe1');d=ImageDraw.Draw(panel)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
box=(1060,242,1260,411)
for i,(l,m) in enumerate([('Original / Reference',aligned),('452',control),('50 %',Image.blend(aligned,control,.5))]):
 x=420*i+10
 d.text((x,9),l,font=font,fill='#38291f')
 panel.paste(m.crop(box).resize((400,338)),(x,50))
 for a in range(1080,1260,20):
  px=x+2*(a-box[0]);d.text((px,29),str(a),font=font,fill='#38291f',anchor='mt')
  for b in range(260,411,20):
   py=50+2*(b-box[1]);d.ellipse((px-1,py-1,px+1,py+1),fill='#4de0d6')
 for b in range(260,411,20):
  d.text((x+1,50+2*(b-box[1])-18),str(b),font=font,fill='#4de0d6',stroke_width=1,stroke_fill='#181917')
 panel.paste(m.crop((876,175,1310,434)).resize((400,239)),(x,425))
panel.save('PIE_CORREA_B_COTEJO_ASIENTO.jpg',quality=92,optimize=True)
