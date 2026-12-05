from pathlib import Path
import json,sys
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.lib.colors import HexColor
D=Path(sys.argv[1])
W,H=148*mm,210*mm
for name,f in [('Serif','LiberationSerif-Regular.ttf'),('Bold','LiberationSerif-Bold.ttf')]:
    font=next(Path('/usr/share/fonts/truetype').glob('liberation*/'+f))
    pdfmetrics.registerFont(TTFont(name,str(font)))
games=json.loads((D/'juegos.json').read_text())
body=ParagraphStyle('text',fontName='Serif',fontSize=10.6,leading=12.8,textColor=HexColor('#241b17'))
def draw(c,text,x,w,top):
    r=Paragraph(text,body)
    _,h=r.wrap(w,H)
    r.drawOn(c,x,top-h)
    return top-h
for append in (False,True):
    c=canvas.Canvas(str(D/('CUADERNO_ILUSTRADO_V5_2.pdf' if append else 'puzzles.pdf')),pagesize=(W,H))
    c.setTitle('Cuaderno de Elian | cinco juegos ilustrados')
    for j,(cid,title,prompt,answer) in enumerate(games,1):
        x,y,w,h=11*mm,15*mm,126*mm,180*mm
        c.drawImage(str(D/'laminas'/(cid+'.jpg')),x,y,w,h)
        c.setFillColor(HexColor('#3a2a20')); c.setFont('Bold',8); c.drawString(17*mm,44*mm,'CUADERNO DE ELIAN  ·  '+str(j))
        c.setFont('Bold',16); c.drawString(17*mm,37.5*mm,title)
        assert draw(c,prompt,17*mm,114*mm,35.8*mm) >= 16*mm, title
        c.showPage()
    if append:
        c.setFillColor(HexColor('#241b17')); c.setFont('Bold',22); c.drawString(17*mm,184*mm,'Soluciones')
        y=174*mm
        for j,(cid,title,prompt,answer) in enumerate(games,1):
            y=draw(c,f'<b>{j}. {title}.</b> {answer}',17*mm,114*mm,y)-5*mm
        c.showPage()
    c.save()
