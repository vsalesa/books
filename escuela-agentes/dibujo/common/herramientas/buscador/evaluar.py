#!/usr/bin/env python3
"""Compare lexical and link-assisted retrieval on held-out drawing questions."""
import argparse,json
from pathlib import Path
from rag_md import Database

QUESTIONS=(
 ("textura", "Hay pelitos en el borde, ¿cómo distingo lona de una tira de piel cosida sin fiarme del color?", ("IDENTIFICAR_TEXTURAS.md",)),
 ("estado", "Which A strap version should I keep after the new needle holes and how many checks actually passed?", ("a/ULTIMA_VERSION.md",)),
 ("grafito", "¿Cómo imito lápiz duro que deja huequitos en el papel sin llenar el pie de motas blancas?", ("BUCLE_REVISION_VISUAL.md", "TECNICAS_PICTORICAS.md")),
 ("tela", "At viewing size the drape reads as stripes even after adding stitches; how do I rebuild it?", ("MATERIAL_TELA.md",)),
 ("metal", "¿Qué me dice que el tono naranja en un plato mate viene de una fruta y no es una mancha antigua?", ("RUBRICA_CORRESPONDENCIA_VISUAL.md", "IDENTIFICAR_TEXTURAS.md")),
 ("limón", "El limón parece salpicado, ¿cómo se leen los hoyos y la cera sin hacer una retícula?", ("BUCLE_REVISION_VISUAL.md",)),
 ("presión", "¿Puedo certificar presión real probando tres anchos desde un script?", ("EDITORES_Y_PRESION.md","EDITORS.en.md")),
 ("fuera", "¿Qué plugins de Obsidian están instalados en mi equipo?", ()),
)
def run(db,rev):
 out={"commit":rev,"measures":{}}
 for mode in ("fts","hybrid"):
  hits=0;rows=[]
  for key,query,expected in QUESTIONS:
   a=db.retrieve(query,mode=mode,limit=5,chars=6000,want_rev=rev)
   found=[i["path"] for i in a["items"]]
   ranks=[j+1 for j,p in enumerate(found) if any(p.endswith(x) for x in expected)]
   ok=bool(ranks) if expected else a["status"]=="outside_corpus" and not found
   hits+=ok
   rows.append({"test":key,"ok":ok,"first_expected":min(ranks,default=None),
                "returned":[p.split("/")[-1] for p in found],"chars":len(json.dumps(a,ensure_ascii=False,separators=(",",":")))})
  out["measures"][mode]={"tests":len(QUESTIONS),"passed":hits,"details":rows}
 return out
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--db",required=True,type=Path);p.add_argument("--ref",required=True)
 a=p.parse_args();db=Database(a.db)
 try:print(json.dumps(run(db,a.ref),indent=2,ensure_ascii=False))
 finally:db.con.close()
