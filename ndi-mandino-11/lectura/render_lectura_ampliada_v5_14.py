#!/usr/bin/env python3
"""A5 reader proof. Stage man/Cxx.md, art/Cxx.png, art/ICxx.png, and puzzles.pdf."""
import hashlib, html, io, json, os, re, subprocess, sys, unicodedata
from pathlib import Path
from math import isclose
import fitz
from PIL import Image
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, PageBreak, Spacer, KeepTogether, Image as Figure)
from reportlab.lib.enums import TA_CENTER
D=Path(sys.argv[1]).resolve(); OUT=Path(sys.argv[2]).resolve()
for k in ('jpg','pdf','check'): (D/k).mkdir(exist_ok=True)
FONT=Path(os.environ.get("BOOKS_FONT_DIR","/usr/share/fonts/truetype/liberation"))
for key,fn in [('Serif','LiberationSerif-Regular.ttf'),('SerifB','LiberationSerif-Bold.ttf'),('SerifI','LiberationSerif-Italic.ttf'),('Sans','LiberationSans-Regular.ttf')]:
    pdfmetrics.registerFont(TTFont(key,str(FONT/fn)))
pdfmetrics.registerFontFamily('Serif',normal='Serif',bold='SerifB',italic='SerifI',boldItalic='SerifB')
W,H=148*mm,210*mm; l=17*mm; r=17*mm
gray=colors.HexColor('#403f3c')
style={
 'body':ParagraphStyle('body',fontName='Serif',fontSize=11.4,leading=15.0,spaceAfter=5.1,allowWidows=0,allowOrphans=0,textColor=colors.HexColor('#1e1e1c')),
 'title':ParagraphStyle('ct',fontName='SerifB',fontSize=25,leading=28,alignment=TA_CENTER,spaceAfter=10),
 'label':ParagraphStyle('cl',fontName='Sans',fontSize=9.0,leading=12,alignment=TA_CENTER,textColor=gray,spaceAfter=7),
 'scene':ParagraphStyle('sep',fontName='Serif',fontSize=11,leading=12,alignment=TA_CENTER,textColor=gray,spaceBefore=6,spaceAfter=9,keepWithNext=True),
 'cover':ParagraphStyle('cover',fontName='SerifB',fontSize=43,leading=50,alignment=TA_CENTER,spaceAfter=12),
 'cover_sub':ParagraphStyle('sub',fontName='Serif',fontSize=16,leading=21,alignment=TA_CENTER,spaceAfter=14),
}
games={2:"Los tres bultos",5:"Dos cambios de sitio",8:"La trampa de la balanza",11:"Un camino para la feria",14:"La vasija y los tres testigos"}
game_after_scene={2:2,5:1,8:1,11:2,14:2}
anchors={5:"dibujó los dos árboles separados por una raya.",8:"el polvo que ahora tenía debajo.",14:"Entonces soltó."}
identity={}; meta={'chapters':{},'games':{},'openers':{},'insets':{}}
def tag(f,k,v): f._booktag=(k,v); return f
class Proof(BaseDocTemplate):
 def afterFlowable(self,f):
    if not hasattr(f,'_booktag'): return
    k,v=f._booktag
    if k=='chapters':
      cid,title=v; self.canv.bookmarkPage(cid);self.canv.addOutlineEntry(title,cid,level=0);meta[k][cid]=self.page
    elif k=='games':
      self.canv.bookmarkPage("J"+v); self.canv.addOutlineEntry("Juego "+games[int(v[1:])],"J"+v,level=0);meta[k][v]=self.page
    else: meta[k][v]=self.page
def footer(c,d):
 if d.page==1:return
 c.setStrokeColor(colors.HexColor('#d2d1cc'));c.setLineWidth(.3);c.line(68*mm,11.8*mm,80*mm,11.8*mm)
 c.setFont('Sans',8);c.setFillColor(gray);c.drawCentredString(W/2,7.8*mm,str(d.page))
def fmt(s):
 s=html.escape(s);s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
 return re.sub(r'\*([^*]+?)\*',r'<i>\1</i>',s)
def fig(name,width,cat,cid):
 p=D/'art'/f'{name}.png'
 identity[name]=hashlib.sha256(p.read_bytes()).hexdigest()
 im=Image.open(p).convert("L")
 im.thumbnail((1250,1450),Image.Resampling.LANCZOS)
 dest=D/"jpg"/f'{name}.jpg'; im.save(dest,quality=85,optimize=True)
 a,b=im.size
 f=Figure(str(dest),width=width*mm,height=width*mm*b/a)
 f.hAlign='CENTER';return tag(f,cat,cid)
doc=Proof(str(D/'pdf'/'core.pdf'),pagesize=(W,H),title="El pequeño gran vendedor | Lectura de trabajo V5.14 · 5 de diciembre")
doc.addPageTemplates(PageTemplate(id="A5",frames=Frame(l,15*mm,W-l-r,H-30*mm,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0),onPage=footer))
story=[Spacer(1,63*mm),Paragraph('El pequeño gran vendedor',style['cover']),Paragraph('Lectura de trabajo V5.14 · 5 de diciembre',style['cover_sub']),Paragraph('Borrador en ampliación · 15 capítulos · 5 juegos',style['label']),PageBreak()]
src={}
for n in range(1,16):
 cid=f'C{n:02}'
 lines=(D/'man'/f'{cid}.md').read_text(encoding="utf-8").splitlines()
 assert lines[0].strip()==f"# Capítulo {n}" and lines[1].startswith('## ')
 title=lines[1][3:]
 ps=re.split(r'\n\s*\n','\n'.join(lines[2:]).strip())
 src[cid]=[p for p in ps if p!='***']
 story.append(tag(Paragraph(f'CAPÍTULO {n}',style['label']),'chapters',(cid,f'{n}. {title}')))
 story.extend([Paragraph(fmt(title),style['title']),fig(cid,58 if n==1 else 112,'openers',cid),Spacer(1,10)])
 marks=0; scene=0
 for i,p in enumerate(ps):
    if p=='***':
      scene+=1
      if scene==game_after_scene.get(n):
        story.extend([PageBreak(),tag(Spacer(1,1),'games',cid),PageBreak()])
      else: story.append(Paragraph('· · ·',style['scene']))
      continue
    q=Paragraph(fmt(p.replace('\n',' ').strip()),ParagraphStyle('closefit',parent=style['body'],spaceAfter={2:4.5,5:4.15,8:4.45,10:3.85,13:4.6,14:4.25}.get(n,5.1),leading={4:14.65,5:13.9,8:14.7,10:14.6,14:14.55}.get(n,15.0)))
    if n in anchors and anchors[n] in p:
      marks+=1; story.append(KeepTogether([q,Spacer(1,3),fig('I'+cid,{5:110,8:110,14:94}[n],'insets',cid),Spacer(1,13)]))
    else: story.append(q)
 assert marks==(1 if n in anchors else 0), (cid,marks)
 if n!=15:story.append(PageBreak())
doc.build(story)
assert set(meta['chapters'])==set(meta['openers']) and len(meta['chapters'])==15
assert len(set(identity.values()))==18 and len(meta['insets'])==3 and len(meta['games'])==5
d=fitz.open(D/'pdf'/'core.pdf')
with fitz.open(D/'puzzles.pdf') as puzzles:
 for i,(cid,pn) in enumerate(meta['games'].items()):
    p=d[pn-1]
    assert p.get_text().strip()==str(pn) and not p.get_image_info(),(cid,pn)
    p.show_pdf_page(fitz.Rect(0,0,W,H),puzzles,i,overlay=False)
d.set_metadata({'title':'El pequeño gran vendedor · Lectura de trabajo V5.14 · 5 de diciembre','subject':'PDF A5 de trabajo; no es una edición definitiva'})
d.save(OUT,garbage=4,deflate=True);d.close()
def norm(t):
 t=unicodedata.normalize("NFKC",t).replace('\u00ad','')
 return re.sub(r'\s+',' ',t).strip()
def modeltxt(t):return norm(re.sub(r'\*','',t))
def pt(p):
 return p.get_text(clip=fitz.Rect(0,0,W,H-15*mm),sort=True)
with fitz.open(OUT) as pdf:
    for p in pdf: assert isclose(p.rect.width/mm,148,abs_tol=.002) and isclose(p.rect.height/mm,210,abs_tol=.002)
    for n in range(1,16):
      cid=f'C{n:02}'; pn=meta['chapters'][cid]
      nxt=meta['chapters'].get(f'C{n+1:02}',len(pdf)+1)
      game=meta['games'].get(cid)
      text=norm(" ".join(pt(pdf[i]) for i in range(pn-1,nxt-1) if i+1!=game)).replace('· · ·','')
      text=norm(text)
      assert len(pdf[pn-1].get_image_info())>=1 and meta['openers'][cid]==pn
      start=text.index(modeltxt(src[cid][0]))
      expected=modeltxt(" ".join(src[cid]))
      received=norm(text[start:])
      if received!=expected:
        i=next((i for i,(a,b) in enumerate(zip(expected,received)) if a!=b),min(len(expected),len(received)))
        raise RuntimeError(f'{cid}: text differs at {i}: expected {expected[i:i+100]!r}; actual {received[i:i+100]!r}')
    for cid,pn in meta['games'].items():
      txt=norm(pt(pdf[pn-1]))
      assert "CUADERNO DE ELIAN" in txt and games[int(cid[1:])] in txt and meta['chapters'][cid]<pn<meta['chapters'][f'C{int(cid[1:])+1:02}']-1 and pt(pdf[pn]).strip(),(cid,pn,txt)
    for cid,pn in meta['insets'].items(): assert len(pdf[pn-1].get_image_info())>=1 and anchors[int(cid[1:])] in norm(pt(pdf[pn-1])),(cid,pn)
    assert norm(pt(pdf[-1])).endswith('lo dejó con el camino de verdad hacia arriba.')
    meta['final']=len(pdf)
    for p in pdf:
       images=p.get_image_info()
       if p.number+1 in meta['games'].values():
         assert len(images)==1
         x0,y0,x1,y1=images[0]['bbox'];assert x0<=.05 and x1>=W-.05 and y0<=.05 and y1>=H-.05,(p.number, x0,y0,x1,y1)
         hits=[word for word in p.get_text('words') if word[4]==str(p.number+1)]
         assert len(hits)==1 and H-15*mm<hits[0][1]<H-7*mm and abs((hits[0][0]+hits[0][2])/2-W/2)<.1,(p.number,hits)
         continue
       for image in images:
         x0,y0,x1,y1=image['bbox'];assert x0>=10.9*mm-.5 and x1<=W-10.9*mm+.5 and y0>=10*mm and y1<=H-14*mm,(p.number,x0,y0,x1,y1)
    meta['pages']=len(pdf)
    for pn in sorted(set([1,meta['final']]+[p for k in ('openers','insets','games') for p in meta[k].values()])):
       pdf[pn-1].get_pixmap(matrix=fitz.Matrix(.88,.88),alpha=False).save(D/'check'/f'{pn:03}.png')
meta['sha256']=hashlib.sha256(OUT.read_bytes()).hexdigest();meta['bytes']=OUT.stat().st_size
(D/'check'/'layout.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
print(json.dumps(meta,ensure_ascii=False))
