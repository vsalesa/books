"""Comparison of desk study renders; controlled replay from the same material."""
from PIL import Image, ImageDraw, ImageFont
import sys
images=[Image.open(p).convert('RGB') for p in sys.argv[1:4]]
assert all(im.size==(1100,820) for im in images)
w=330
panel=Image.new('RGB',(3*w,572),'#f4ede3')
d=ImageDraw.Draw(panel)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
for i,(label,im) in enumerate(zip(('Antes','Revisión · esmalte','Control · sin brillo nuevo'),images)):
    x=w*i
    d.text((x+10,7),label,fill='#38291f',font=font)
    box=(728,573,900,698)
    crop=im.crop(box).resize((310,225),Image.Resampling.LANCZOS)
    panel.paste(crop,(x+10,32))
    panel.paste(crop.convert('L').resize((129,94),Image.Resampling.LANCZOS),(x+10,268))
    pic=im.copy();pic.thumbnail((308,197),Image.Resampling.LANCZOS)
    panel.paste(pic,(x+10,368))
    d.text((x+153,277),'Detalle en gris',fill='#38291f',font=small)
    d.text((x+153,297),'Escena reducida abajo',fill='#38291f',font=small)
panel.save(sys.argv[4],quality=89,optimize=True)
