"""Generate review panels from our versioned render; no painting changes."""
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
im=Image.open("BODEGON_ESCRITORIO.jpg").convert("RGB")
large=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",18)
small=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",14)
bindings=[
 ("B · Candelabro: bandeja, fuste y pie",(522,310,744,678)),
 ("T · Tintero: boca, caras y pies",(728,568,909,716)),
 ("E · Libro: lomo, corte y apoyo",(140,536,534,716)),
 ("P · Paño: cresta, valle y canto",(0,686,540,820)),
 ("A · Sombras y apoyos",(143,628,906,723)),
]
out=Image.new("RGB",(1140,770),"#ebe4d9")
d=ImageDraw.Draw(out)
d.text((20,12),"Bodegón de escritorio: controles del render fijo",font=large,fill="#302520")
for i,(label,bbox) in enumerate(bindings):
    col,row=i%3,i//3
    x,y=20+col*367,58+row*350
    d.text((x,y-12),label,font=small,fill="#302520")
    c=im.crop(bbox);c.thumbnail((345,142))
    gray=ImageOps.grayscale(c).convert("RGB")
    out.paste(c,(x+(345-c.width)//2,y+13))
    out.paste(gray,(x+(345-gray.width)//2,y+174))
    d.text((x+1,y+153),"Color",font=small,fill="#302520")
    d.text((x+1,y+315),"Misma conversión global en gris",font=small,fill="#302520")
out.save("BODEGON_ESCRITORIO_RECORTES_AUDITORIA.jpg",quality=89,optimize=True)
