import json
from pathlib import Path
import tempfile
import sqlite3
import subprocess
from unittest.mock import patch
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
 def test_index_preserves_paragraph_table_list_and_code(self):
  p=("This is a wrapped paragraph with an important caveat." 
     "\nContinuation with the exact exception.")
  table="| Column | Metric |\n|--|--|\n| A | 47 |"
  listing="- Step alpha\n  continuation\n- Step beta"
  code='```python\n# Not a heading\nprint("gamma")\n```'
  src="# A\n\n"+ "\n\n".join([p,table,listing,code])+"\n\n## A\nabre\n"
  rows=list(heading_chunks(src))
  self.assertEqual([x[4] for x in rows],[p,table,listing,code,"abre"])
  self.assertEqual((rows[0][2],rows[0][3]),(3,4))
  self.assertEqual(rows[-1][1],"a-1")
 def test_budget_returns_citation_not_truncated_paragraph(self):
  path=S+"es/ejemplos/c/large.md"
  giant="Palabraclave "+("larga descripción "*900)
  self.documents[path]="# Section\n\n"+giant+"\n"
  self.sync()
  rows=list(heading_chunks(self.documents[path]))
  self.assertEqual(rows[0][4],giant)
  answer=self.db.retrieve("palabraclave",chars=1000)
  self.assertEqual(answer["items"][0]["text"],"")
  self.assertEqual(answer["items"][0]["content_status"],"source_required_budget")
  self.assertTrue(answer["items"][0]["url"].endswith("#L3-L3"))
  self.assertEqual(answer["status"],"requires_source_read")
 def test_old_schema_reindexes_even_when_hash_is_identical(self):
  self.sync()
  with self.db.con:self.db.con.execute("DELETE FROM meta WHERE key='retrieval_format'")
  with self.assertRaises(ValueError):self.db.retrieve("costura")
  self.assertEqual(self.sync(),(3,0))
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
 def test_low_decision_budget_keeps_every_canonical_pointer(self):
  from rag_md import PROFILES
  routes=PROFILES["correa-a"]
  for label,path,anchor,keys in routes:
   local=S+"es/"+path.removeprefix(S)
   self.documents[local]="# Estado\n\n[Prueba](../../../../../ejemplos/cuenco/uno.jpg)\n\n"+("detalle "*1000)+"\n"
  self.sync()
  packet=self.db.decision("hilo","correa-a",want_rev=REV,chars=2400)
  self.assertEqual(packet["status"],"missing_context")
  self.assertEqual(packet["source_base"],f"https://raw.githubusercontent.com/{REPO}/{REV}/")
  self.assertLessEqual(len(json.dumps(packet,ensure_ascii=False,separators=(',',':'))),2400)
  self.assertTrue(all(any(x["source"].startswith(S+"es/"+path.removeprefix(S))
                         for x in packet["items"]) for _,path,_,_ in routes))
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
 def test_language_decision_selects_language_specific_documents_and_shared_raster(self):
  loc="ejemplos/cuenco/"
  latest=loc+"pruebas/pie/correas/a/ULTIMA_VERSION.md"
  rev=loc+"pruebas/pie/correas/a/costuras/revision/REVISION_ACTUAL.md"
  control=loc+"pruebas/pie/correas/conjunto/revision/CONTROL_CORREAS.md"
  rubric="skills/copiar-por-observacion/RUBRICA_CORRESPONDENCIA_VISUAL.md"
  material="skills/copiar-por-observacion/IDENTIFICAR_TEXTURAS.md"
  for lang in ("es","en"):
   pre=S+lang+"/"
   self.documents[pre+latest]="# Strap A\n\n476–478 rejected; A452 coverage only.\n\n[Photo](../../../../../../../ejemplos/cuenco/shared.jpg)\n"
   self.documents[pre+rev]="# Review\n\n476–478 rejected; F2/F3 479–481 rejected.\n"
   self.documents[pre+control]="# All straps\n\nTotal 1/30.\n\n"+"\n\n".join("## "+h+"\n\nDescription." for h in
    ("A · front","B · instep","C · ankle","D · heel side","Shared junctions"))
   self.documents[pre+rubric]="# Rubric\n\n| M2d | 0.80 | Mat |\n| L2g | 0.45 | Light |\n"
   self.documents[pre+material]="# Material\n\n## Mixed materials on one part\n\nThread and reflection.\n"
  self.sync()
  response=self.db.decision("stitch","correa-a",want_rev=REV,lang="en")
  self.assertEqual(response["status"],"requires_visual_review")
  self.assertEqual(response["missing"],[])
  self.assertTrue(all(x["path"].startswith(S+"en/") for x in response["items"]))
  self.assertTrue(response["visual"]["study"].endswith(S+"ejemplos/cuenco/shared.jpg"))
  self.assertIn("A452",response["items"][0]["text"])
  self.documents.pop(S+"en/"+control)
  self.sync()
  response=self.db.decision("stitch","correa-a",want_rev=REV,lang="en")
  self.assertEqual(response["status"],"missing_context")
  self.assertTrue(all("/es/" not in x["path"] for x in response["items"]))
 def test_known_missing_search_source_has_raw_url_and_can_be_opened(self):
  self.sync()
  path=S+"skills/regla.md"
  result=self.db.cascade("nonexistent",want_rev=REV,require_paths=(path,))
  self.assertEqual(result["required_source_review"],[
   {"path":path,"url":f"https://github.com/{REPO}/blob/{REV}/{path}",
    "exists_in_snapshot":True}])
  raw=self.db.open_source(path,REV,loader=lambda p:self.documents[p].encode())
  self.assertEqual(raw["text"],self.documents[path])
  with self.assertRaises(ValueError):
   self.db.open_source(path,REV,loader=lambda _:b"tampered")
 def test_qmd_export_refresh_changes_only_owned_tracked_files(self):
  self.sync()
  dest=Path(self.tmp.name)/"owned-corpus"
  index={p:blob_id(t.encode()) for p,t in self.documents.items()}
  self.assertEqual(self.db.export_qmd(dest,REPO,REV,index,lambda p:self.documents[p].encode()),(3,0))
  self.assertEqual(self.db.export_qmd(dest,REPO,REV,index,lambda p:self.fail("unchanged blob fetched")),(0,0))
  (dest/"private.md").write_text("Don't overwrite or delete.")
  with self.assertRaises(ValueError):
   self.db.export_qmd(dest,REPO,REV,index,lambda p:b"")
  self.assertEqual((dest/"private.md").read_text(),"Don't overwrite or delete.")
 def qmd_fixture(self):
  root=Path(self.tmp.name)
  idx=root/"qmd.sqlite"
  model=root/"embed.gguf";model.write_bytes(b"GGUF")
  c=sqlite3.connect(idx)
  c.executescript("""
    CREATE TABLE documents(collection TEXT,path TEXT,hash TEXT,active INT);
    CREATE TABLE content(hash TEXT,doc TEXT);
    CREATE TABLE content_vectors(hash TEXT,model TEXT,seq INT,total_chunks INT);
  """)
  for p,t in self.documents.items():
   h=blob_id(t.encode())
   c.execute("INSERT OR IGNORE INTO content VALUES (?,?)",(h,t))
   c.execute("INSERT INTO documents VALUES ('drawing',?,?,1)",(p[len(S):],h))
   c.execute("INSERT INTO content_vectors VALUES (?,?,0,1)",(h,str(model)))
  c.commit();c.close()
  return {"exe":Path("/bin/true"),"db":idx,"model":model,"rev":REV,"collection":"drawing"}
 def test_cascade_uses_local_qmd_only_for_gap_and_reads_canonical_paragraph(self):
  self.sync()
  cfg=self.qmd_fixture()
  payload='[{"file":"qmd://drawing/skills/regla.md","line":5,"snippet":"untrusted guess"}]'
  with patch("rag_md.subprocess.run",return_value=subprocess.CompletedProcess([],0,payload,"")) as run:
   result=self.db.cascade("describa especialinexistente",want_rev=REV,qmd=cfg)
   self.assertEqual(run.call_count,1)
   self.assertEqual(result["fallback"],"qmd_candidates")
   self.assertEqual(result["items"][0]["text"],"Separar las masas luminosas de la unión.")
   self.assertEqual(result["items"][0]["source"],"qmd_candidate_reopened")
   self.assertNotIn("untrusted guess",json.dumps(result))
   self.db.cascade("hilo cosido",want_rev=REV,qmd=cfg)
   self.assertEqual(run.call_count,1)
 def test_qmd_stale_content_cannot_run_or_fill_a_missing_requirement(self):
  self.sync()
  cfg=self.qmd_fixture()
  with sqlite3.connect(cfg["db"]) as c:
   c.execute("UPDATE content SET doc=doc||'tampered'")
  with patch("rag_md.subprocess.run") as run:
   result=self.db.cascade("specialinexistente",want_rev=REV,qmd=cfg)
   run.assert_not_called()
  self.assertEqual(result["fallback"],"stale_or_unverified_qmd_index")
  self.assertEqual(result["status"],"requires_source_read")
  self.assertEqual(result["items"],[])
  answer=self.db.decision("hilo","correa-a",want_rev=REV,chars=6000,qmd=cfg)
  self.assertEqual(answer["status"],"missing_context")
  self.assertTrue(answer["missing"])
 def test_outside_evidence(self):
  self.sync()
  out=self.db.retrieve("¿Qué plugins de Obsidian están instalados en mi equipo?")
  self.assertEqual(out["status"],"outside_corpus")
  self.assertEqual(out["items"],[])
if __name__=="__main__":unittest.main()
