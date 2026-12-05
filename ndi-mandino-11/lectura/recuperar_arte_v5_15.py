"""Recupera los recursos exactos de la prueba A5 V5.15. No depende de una galería cambiante."""
from pathlib import Path
import fitz,hashlib,re,json,sys
D=Path(sys.argv[1]).resolve(); source=Path(sys.argv[2]).resolve()
assert hashlib.sha256(source.read_bytes()).hexdigest()=="dfd1c74ddf666d6390ab707de6f9f4bf21ae72c89f187b1f97bcad246c288925"
(D/'art').mkdir(exist_ok=True)
with fitz.open(source) as d, fitz.open() as games:
    toc=d.get_toc()
    op={}
    for _,t,p in toc:
        m=re.match(r'(\d+)\. ',t)
        if m:op[p]=f'C{int(m[1]):02}'
    assert len(op)==15
    inset={41:'IC05',65:'IC08',102:'IC14'}
    for pn,name in (op|inset).items():
        pic=d[pn-1].get_image_info(xrefs=True)
        assert len(pic)==1 and pic[0]['xref']>0
        data=d.extract_image(pic[0]['xref'])
        assert data['ext']=='jpeg'
        (D/'art'/(name+'.jpg')).write_bytes(data['image'])
    pp=[p for _,t,p in toc if t.startswith('Juego ')]
    assert len(pp)==5
    for pn in pp:
        games.insert_pdf(d,from_page=pn-1,to_page=pn-1)
        p=games[-1]
        footer=[w for w in p.get_text('words') if w[4]==str(pn) and w[1]>p.rect.height-42.5]
        assert len(footer)==1,(pn,footer)
        p.add_redact_annot(fitz.Rect(footer[0][:4]),fill=False,cross_out=False)
        p.apply_redactions(images=0,graphics=0,text=0)
        assert 'CUADERNO DE ELIAN' in p.get_text() and len(p.get_image_info())==1
    games.save(D/'puzzles.pdf',garbage=4,deflate=True)
