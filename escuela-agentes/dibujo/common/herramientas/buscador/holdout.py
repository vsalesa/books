"""Small secondary check. Not a claim of artistic quality."""
import argparse,json
from pathlib import Path
from rag_md import Database
tests=[
 ("esmalte-indirecto","El recipiente luce pintado del mismo tono de punta a punta. ¿Qué señales debería buscar para que el destello parezca formar parte del acabado cocido, y no una raya blanca añadida?",["IDENTIFICAR_TEXTURAS.md","RUBRICA_CORRESPONDENCIA_VISUAL.md"]),
 ("cierre-sandalia","Si ya hay una variante de retorno conservada, ¿puedo cerrar toda la sandalia? ¿Qué piezas siguen sin validar según el registro vigente?",["CONTROL_CORREAS.md","CHECKLIST_REVISION.md"]),
 ("limites-contexto","¿Qué archivos e imágenes puede leer el siguiente agente sin tragarse el historial de pruebas, y qué debe dejar fuera?",["CONTEXTO_DE_TANDA.md","GESTION_CONTEXTO.md"]),
 ("transferencia-fría","¿Cómo demuestro que otro agente empieza de cero y que detecta defectos sin copiar las pistas que yo ya le di?",["PRUEBA_TRANSFERENCIA.md","REVISION_AUTONOMA.md"]),
]
p=argparse.ArgumentParser();p.add_argument("--db",required=True,type=Path);p.add_argument("--ref",required=True);a=p.parse_args()
db=Database(a.db)
out={}
for m in ("fts","hybrid"):
 rows=[]
 for k,q,want in tests:
  results=db.retrieve(q,mode=m,limit=5,chars=6000,want_rev=a.ref)
  paths=[x["path"] for x in results["items"]]
  rows.append({"test":k,"match":any(p.endswith(tuple(want)) for p in paths),"top":[p.split("/")[-1] for p in paths]})
 out[m]=rows
print(json.dumps(out,ensure_ascii=False,indent=2))
