"""From prepared pie-correas staging: python SCRIPT original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png."""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
base = np.asarray(panels[3][1])
# Diagnostic only. Neither reference nor study is repainted.
control=Image.fromarray(base)
crop=(1180,255,1308,365)
foot=(876,175,1310,434)
sheet=Image.new('RGB',(1260,830),'#f4ede3')
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
guide=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
views=[('Original anclado',aligned),('452 · Control',control),('Superposición al 50 %',Image.blend(aligned,control,.5))]
# Mark only visible landmarks. Colors correspond by function, not shared coordinates.
points=[[(1287,322),(1248,333),(1289,349)],[(1282,314),(1249,329),(1274,332)],[]]
colors=['#87e2cc','#ffc279','#eedcff']
markers=['1','2','3']
for i,(label,m) in enumerate(views):
 x,y=420*i+10,0
 draw.text((x+15,12),label,font=font,fill='#38291f')
 tile=m.crop(crop).resize((384,330),Image.Resampling.BICUBIC)
 sheet.paste(tile,(x+8,45))
 sheet.paste(tile,(x+8,388))
 for j,(xx,yy) in enumerate(points[i]):
    u=x+8+3*(xx-crop[0]); v=388+3*(yy-crop[1])
    draw.ellipse((u-7,v-7,u+7,v+7),outline=colors[j],width=3)
    draw.text((u+8,v-10),markers[j],font=guide,fill=colors[j],stroke_width=1,stroke_fill='#38291f')
 q=m.crop(foot).resize((114,68))
 sheet.paste(q,(x+292,757))
draw.text((18,721),'1 · Curva visible   2 · Transición lateral   3 · Perfil de suela',font=guide,fill='#38291f')
draw.text((18,740),'Los puntos orientan; no autorizan un calco ni una unión detrás del talón.',font=guide,fill='#38291f')
sheet.save('PIE_CORREA_D_TALON_ANCLAJES.jpg',quality=84,optimize=True)
