import json
from pathlib import Path
import tempfile
import unittest
from rag_md import Database, blob_id, heading_chunks, DEFAULT_SCOPE

REV="a"*40
REPO="vsalesa/books"
S=DEFAULT_SCOPE
class RetrievalTest(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory()
  self.db=Database(Path(self.tmp.name)/"test.sqlite")
  self.documents={
   S+"ejemplos/c/ULTIMA_VERSION.md":"# Estado\n\nLa prueba 475 no incorporada. La base sigue siendo la 452.\n",
   S+"ejemplos/c/TABLERO_DE_PROGRESO.md":"# Ensayos\n\n## Costura de A\n\nHilo cosido del canto: ensayo descartado. [Cuero](../../skills/regla.md#degradado).\n\n"+"desgaste sin resolver\n"*150,
   S+"skills/regla.md":"# Regla\n\n## Degradado\n\nSeparar las masas luminosas de la unión.\n",
  }
 def tearDown(self):
  self.db.con.close();self.tmp.cleanup()
 def sync(self,rev=REV):
  return self.db.sync(REPO,rev,{k:blob_id(v.encode()) for k,v in self.documents.items()},lambda k:self.documents[k].encode())
 def test_incremental_and_stale(self):
  self.assertEqual(self.sync(),(3,0))
  self.assertEqual(self.sync(),(0,0))
  self.documents.pop(S+"ejemplos/c/TABLERO_DE_PROGRESO.md")
  d=S+"ejemplos/c/ULTIMA_VERSION.md"
  self.documents[d]="# Estado\n\nBase 480, candidata.\n"
  self.assertEqual(self.sync("b"*40),(1,1))
  self.assertEqual(self.db.retrieve("475",want_rev="b"*40)["items"],[])
  with self.assertRaises(ValueError):self.db.retrieve("costura",want_rev=REV)
 def test_lexical_and_graph(self):
  self.sync()
  a=self.db.retrieve("hilo cosido",mode="fts",chars=4500)
  b=self.db.retrieve("hilo cosido",mode="hybrid",chars=4500)
  self.assertTrue(all(x["path"].endswith("TABLERO_DE_PROGRESO.md") for x in a["items"]))
  self.assertTrue(any(x["path"].endswith("regla.md") and x["source"]=="link" for x in b["items"]))
  self.assertTrue(all(REV in x["url"] and '#L' in x["url"] for x in b["items"]))
 def test_status_not_confused(self):
  self.sync()
  r=self.db.retrieve("base 452",kind="current")
  self.assertEqual(r["items"][0]["kind"],"current")
  self.assertEqual(r["items"][0]["status"],"mixed")
  self.assertTrue(all(x["kind"]=="current" for x in r["items"]))
 def test_hard_full_output_budget_and_no_whole_board(self):
  self.sync()
  r=self.db.retrieve("desgaste",chars=950,limit=6)
  self.assertTrue(r["items"])
  self.assertLessEqual(len(json.dumps(r,ensure_ascii=False,separators=(',',':'))),950)
  self.assertTrue(all(len(x["text"])<1000 for x in r["items"]))
 def test_chunk_oversized_line(self):
  s="# A\n"+'x'*6000+"\n## A\nabre\n"
  x=list(heading_chunks(s))
  self.assertTrue(all(len(d[4])<=1600 for d in x))
  self.assertEqual(x[-1][1],"a-1")
 def test_scope_and_integrity(self):
  self.sync()
  with self.assertRaises(ValueError):
   self.db.sync(REPO,"b"*40,{"out.md":blob_id(b"test")},lambda _:b"test")
  with self.assertRaises(ValueError):
   self.db.sync(REPO,"b"*40,{S+"wrong.md":blob_id(b"test")},lambda _:b"wrong")
  self.assertEqual(self.db.retrieve("452")["commit"],REV)
 def test_decision_packet_fails_closed(self):
  self.sync()
  packet=self.db.decision("hilo","correa-a",want_rev=REV,chars=6000)
  self.assertEqual(packet["status"],"missing_context")
  self.assertTrue(packet["missing"])
  self.assertTrue("cannot infer" in packet["guard"])
 def test_language_directories_filter_mirrors(self):
  es=S+"wiki/es/MATERIAL.md"
  en=S+"wiki/en/MATERIAL.md"
  self.documents[es]="# Patina\n\nCeramica patina.\n"
  self.documents[en]="# Patina\n\nCeramic patina.\n"
  self.sync()
  self.assertEqual([x["path"] for x in self.db.retrieve("patina",lang="en")["items"]],[en])
  self.assertEqual([x["path"] for x in self.db.retrieve("patina",lang="es-or-shared")["items"]],[es])
 def test_mirror_replaces_legacy_search_copy(self):
  old=S+"skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md"
  current=S+"skills/es/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md"
  self.documents[old]="# Redireccion\n\nLeather [Edicion](../es/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md).\n"
  self.documents[current]="# Material\n\n## Material compuesto en una misma pieza\n\nLeather, hilo y brillo.\n"
  self.sync()
  answer=self.db.decision("hilo","correa-a",want_rev=REV,chars=6000)
  self.assertTrue(any(x["path"]==current for x in answer["items"]))
  hits=self.db.retrieve("Leather",mode="fts",lang="es-or-shared")
  self.assertEqual([x["path"] for x in hits["items"]],[current])
 def test_decision_cannot_silently_drop_strap_sections(self):
  path=S+"ejemplos/cuenco/pruebas/pie/correas/conjunto/revision/CONTROL_CORREAS.md"
  self.documents[path]="# Control\n\nTotal abierto.\n"
  for heading,text in [
      ("A · delantera","452 retenida."),("B · empeine","Pendiente B."),
      ("C · tobillo","365 en estudio."),("D · lateral del talón","Pendiente D."),
      ("Uniones compartidas","Cruces sin validar.")]:
   self.documents[path]+="\n## "+heading+"\n\n"+text+"\n"
  self.sync()
  packet=self.db.decision("hilo","correa-a",want_rev=REV,chars=6000)
  coverage=next(x["subparts"] for x in packet["items"] if x["need"]=="otras piezas y conjunto")
  self.assertEqual(len(coverage),5)
  self.assertTrue(any("365 en estudio" in part["text"] for part in coverage))
  self.documents[path]=self.documents[path].split("## D",1)[0]
  new="c"*40;self.sync(new)
  packet=self.db.decision("hilo","correa-a",want_rev=new,chars=6000)
  self.assertTrue(any("D" in label for label in packet["missing"]))
 def test_language_first_routes_legacy_decision_to_canonical(self):
  es=S+"es/skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md"
  en=S+"en/skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md"
  self.documents[es]="# Patina\n\n## Material compuesto en una misma pieza\n\nPátina e hilo.\n"
  self.documents[en]="# Patina\n\nPatina and thread.\n"
  self.sync()
  packet=self.db.decision("hilo","correa-a",want_rev=REV,chars=6000)
  self.assertTrue(any(x["path"]==es for x in packet["items"]))
  self.assertEqual([x["path"] for x in self.db.retrieve("patina",mode="fts",lang="en")["items"]],[en])
 def test_outside_evidence(self):
  self.sync()
  out=self.db.retrieve("¿Qué plugins de Obsidian están instalados en mi equipo?")
  self.assertEqual(out["status"],"outside_corpus")
  self.assertEqual(out["items"],[])
if __name__=="__main__":unittest.main()
