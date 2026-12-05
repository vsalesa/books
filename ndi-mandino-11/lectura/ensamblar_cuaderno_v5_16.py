"""Adjunta exactamente el cuaderno anterior, con folios originales verificados."""
import fitz,hashlib,json,re,sys
from pathlib import Path
base,core,out=map(Path,sys.argv[1:4])
assert hashlib.sha256(base.read_bytes()).hexdigest()=="dfd1c74ddf666d6390ab707de6f9f4bf21ae72c89f187b1f97bcad246c288925"
pix=lambda p: p.get_pixmap(matrix=fitz.Matrix(.85,.85),alpha=False).samples
ims=lambda p:[(x['digest'].hex(),tuple(round(v,3) for v in x['bbox'])) for x in p.get_image_info(hashes=True)]
with fitz.open(base) as old, fitz.open(core) as d:
 assert len(old)==122 and len(d)==116
 base_toc=old.get_toc()
 assert base_toc[:len(d.get_toc())]==d.get_toc()
 for _,title,pn in base_toc:
    if title.startswith('Juego '):
       d.delete_page(pn-1)
       d.insert_pdf(old,from_page=pn-1,to_page=pn-1,start_at=pn-1)
 d.insert_pdf(old,from_page=116,to_page=121)
 d.set_toc(base_toc)
 m=d.metadata;m['title']='El pequeño gran vendedor · Lectura de trabajo V5.16 con Cuaderno de Elian';d.set_metadata(m)
 d.save(out,garbage=4,deflate=True)
with fitz.open(base) as old, fitz.open(out) as d:
 assert len(d)==122 and old.get_toc()==d.get_toc()
 assert all(a.rect==b.rect for a,b in zip(old,d))
 assert all(ims(a)==ims(b) for a,b in zip(old,d))
 pics=sum(len(ims(p)) for p in d)
 assert pics==29
 assert all(pix(old[i])==pix(d[i]) for i in range(116,122))
 assert pix(old[115])==pix(d[115])
 games=[(t,n) for _,t,n in d.get_toc() if t.startswith('Juego ')]
 for _,p in games:
   assert pix(old[p-1])==pix(d[p-1]),p
 changes=[i+1 for i,(a,b) in enumerate(zip(old,d)) if a.get_text(sort=True)!=b.get_text(sort=True)]
 controls=dict(pages=len(d),story_end=116,images=pics,changed_text_pages=changes,
               unchanged_cuaderno=list(range(117,123)),game_pages=[p for _,p in games],sha256=hashlib.sha256(out.read_bytes()).hexdigest(),bytes=out.stat().st_size)
 out.with_suffix('.json').write_text(json.dumps(controls,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(controls,ensure_ascii=False))
