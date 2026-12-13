"""From prepared pie-correas staging; overlays are diagnostic, never paint."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
ns={'__file__':str(src.resolve()),'__name__':'__main__'}
exec(src.read_text().split('\npanel=')[0],ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
control=panels[3][1]
rect=(1055,260,1165,340)
w,h=440,320
panel=Image.new('RGB',(1356,680),'#f2ebe1')
d=ImageDraw.Draw(panel); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
for i,(label,img) in enumerate([('Original / Reference',aligned),('452',control),('50 %',Image.blend(aligned,control,.5))]):
 x=6+450*i;y=48
 panel.paste(img.crop(rect).resize((w,h)),(x,y))
 d.text((x+1,8),label,font=ft,fill='#38291f')
 for px in range(1060,1161,10):
  dx=x+4*(px-rect[0]); d.text((dx,29),str(px),font=ft,fill='#38291f',anchor="mt")
  for py in range(270,340,10):
   dy=y+4*(py-rect[1])
   d.ellipse((dx-1,dy-1,dx+1,dy+1),fill='#4de0d6')
 for py in range(270,340,10):
  d.text((x+1,y+4*(py-rect[1])-17),str(py),font=ft,fill='#4de0d6',stroke_width=1,stroke_fill='#181917')
 # Mark approximate edges per image, not inferred hidden segments.
 marks=[
  ([(1087,270),(1110,273),(1130,278),(1152,284)],[(1105,307),(1118,313),(1135,321),(1152,330)]),
  ([(1079,285),(1110,284),(1130,288),(1152,299)],[(1093,311),(1118,312),(1135,317),(1152,325)])]
 def points(seq):
  return [(x+4*(a-rect[0]),y+4*(b-rect[1])) for a,b in seq]
 if i<2:
  for seq,c in zip(marks[i],['#37dcd9','#ffa74b']):
   pts=points(seq)
   d.line(pts,fill=c,width=2)
   px,py=pts[0]
   d.ellipse((px-4,py-4,px+4,py+4),outline=c,width=2)
 d.text((x+12,381),'Superior / Upper',font=ft,fill='#167773')
 d.text((x+223,381),'Inferior / Lower',font=ft,fill='#a44b17')
 panel.paste(img.crop((876,175,1310,434)).resize((418,250)),(x+10,413))
panel.save('PIE_CORREA_B_GUIA_BORDES.jpg',quality=92,optimize=True)
