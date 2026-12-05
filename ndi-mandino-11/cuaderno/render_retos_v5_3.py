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
for name,f in [('Serif','LiberationSerif-Regular.ttf'),('Bold','LiberationSerif-Bold.ttf'),('Sans','LiberationSans-Regular.ttf')]:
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
    c=canvas.Canvas(str(D/('CUADERNO_ILUSTRADO_V5_3.pdf' if append else 'puzzles.pdf')),pagesize=(W,H))
    c.setTitle('Cuaderno de Elian | cinco juegos ilustrados')
    for j,(cid,title,prompt,answer) in enumerate(games,1):
        artwork=D/'laminas'/(cid+'.jpg')
        with Image.open(artwork) as im: iw,ih=im.size
        scale=max(W/iw,H/ih)
        w,h=iw*scale,ih*scale
        c.drawImage(str(artwork),(W-w)/2,(H-h)/2,w,h)
        if append:
            c.setStrokeColor(HexColor('#d2d1cc')); c.setLineWidth(.3)
            c.line(68*mm,11.8*mm,80*mm,11.8*mm)
            c.setFillColor(HexColor('#403f3c')); c.setFont('Sans',8)
            c.drawCentredString(W/2,7.8*mm,str(j))
        c.setFillColor(HexColor('#3a2a20')); c.setFont('Bold',8); c.drawString(14*mm,40*mm,'CUADERNO DE ELIAN  ·  '+str(j))
        c.setFont('Bold',16); c.drawString(14*mm,34*mm,title)
        assert draw(c,prompt,14*mm,120*mm,32.2*mm) >= 13*mm, title
        c.showPage()
    if append:
        c.setFillColor(HexColor('#241b17')); c.setFont('Bold',22); c.drawString(17*mm,184*mm,'Soluciones')
        y=174*mm
        for j,(cid,title,prompt,answer) in enumerate(games,1):
            y=draw(c,f'<b>{j}. {title}.</b> {answer}',17*mm,114*mm,y)-5*mm
        c.showPage()
    c.save()
