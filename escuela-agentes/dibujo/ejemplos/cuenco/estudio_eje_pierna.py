#!/usr/bin/env python3
"""Compare two local shin-axis sketches against our own previous RGBA layer."""
import argparse
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageChops

def shift_axis(im, amplitude):
    revised = im.copy()
    # Pivot below the visible shin. Fade to zero at the frame edge and
    # before the ankle strap; no edits to shoe, toes or contact.
    for y in range(1, 150):
        t = y / 150
        dx = amplitude * math.sin(math.pi * t) ** 2 * (1.3 - .6*t)
        row = im.crop((0, y, im.width, y+1))
        row = row.transform(row.size, Image.Transform.AFFINE,
                            (1, 0, -dx, 0, 1, 0), Image.Resampling.BICUBIC)
        revised.paste(row, (0,y))
    box = ImageChops.difference(im, revised).getbbox(alpha_only=False)
    assert box and 0 < box[1] < box[3] <= 150 and box[2] <= im.width
    for y in range(1,150):
        old = im.getchannel("A").crop((0,y,im.width,y+1)).getbbox()
        new = revised.getchannel("A").crop((0,y,im.width,y+1)).getbbox()
        if old and new and old[2] < im.width:
            assert new[2] < im.width, ("clipped edge",y)
    print(amplitude, box)
    return revised

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--out', type=Path, default=Path('PIERNA_EJE_COMPARATIVA.jpg'))
    args = parser.parse_args()
    base = Image.open(args.input).convert('RGBA')
    if base.size != (1320,646):
        parser.error('expected our original 1320x646 RGBA layer')
    variants = [base, shift_axis(base, 7), shift_axis(base, 14)]
    board = Image.new("RGB",(1220,570),"#f3efe6")
    d=ImageDraw.Draw(board)
    try:
        regular="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        bold="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        heading=ImageFont.truetype(bold,28); middle=ImageFont.truetype(bold,19)
        small=ImageFont.truetype(regular,17)
    except OSError:
        heading=middle=small=ImageFont.load_default()
    d.text((24,16),"Estudio de la pierna · dos ajustes de eje",font=heading,fill="#302820")
    d.text((24,56),"Cambios solo en la parte alta de la pierna. No se modifican las sombras ni la sandalia.",font=small,fill="#51463b")
    for i,(name,im) in enumerate(zip(("A · punto de partida","B · ajuste suave","C · ajuste más marcado"),variants)):
        x=24+i*395
        crop=im.crop((866,0,1320,445))
        paper=Image.alpha_composite(Image.new("RGBA",crop.size,"#f7f3eb"),crop)
        board.paste(paper.convert("RGB").resize((378,370),Image.Resampling.LANCZOS),(x,112))
        d.text((x,85),name,font=middle,fill="#44362c")
        u=im.crop((866,0,1320,154)).getchannel("A").resize((245,83),Image.Resampling.LANCZOS)
        ink=Image.new("RGB",u.size,"#48423c")
        board.paste(ink,(x+62,483),u)
    board.save(args.out,quality=94,optimize=True)

if __name__ == '__main__':
    main()
