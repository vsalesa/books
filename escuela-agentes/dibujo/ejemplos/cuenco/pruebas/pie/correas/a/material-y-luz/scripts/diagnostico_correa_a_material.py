"""Diagnostic contact sheet, not a paint layer. Reference pixels are view-only."""
from pathlib import Path
src=Path('estudio_correa_a_flanco_independiente.py')
exec(src.read_text().split(chr(10)+'panel=')[0])
study=panels[3][1]
out=Image.new('RGB',(1010,865),'#f4ede3')
d=ImageDraw.Draw(out)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
for j,(name,ref,img,box) in enumerate([
    ('A · Cara sobre el empeine',aligned,study,(936,238,1115,365)),
    ('B · Giro y encuentro con la plantilla',near_ref,study,(1039,334,1125,411)),
    ('C · Suela: canto delantero y lateral',aligned,study,(887,328,1134,452)),
]):
    y=4+j*285
    d.text((12,y),name,font=font,fill='#38291f')
    for i,(tag,q) in enumerate([('Original',ref),('452 · estudio',img),('Superposición 50 %',Image.blend(ref,img,.5))]):
        x=i*336+10
        d.text((x,y+27),tag,font=font,fill='#38291f')
        crop=q.crop(box)
        fac=min(310/crop.width,222/crop.height)
        out.paste(crop.resize((round(crop.width*fac),round(crop.height*fac)),Image.Resampling.BICUBIC),(x,y+51))
out.save('PIE_CORREA_A_DIAGNOSTICO_MATERIAL.jpg',quality=92,optimize=True)
