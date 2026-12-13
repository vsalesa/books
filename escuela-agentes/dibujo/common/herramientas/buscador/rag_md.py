#!/usr/bin/env python3
"""Citeable, bounded Markdown retrieval for the drawing school (stdlib + SQLite FTS5)."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import sqlite3
import subprocess
import sys
import time
import unicodedata
from urllib.parse import quote, unquote, urlsplit
from urllib.request import urlopen

DEFAULT_SCOPE="escuela-agentes/dibujo/"
DEFAULT_REPO="vsalesa/books"
RETRIEVAL_FORMAT="markdown-units-v1"
STOP=set("a al algo cómo como con cual cuándo cuando de del donde el en es ese eso la las lo los me mi no o para por pueda puede que qué se si sobre su te un una y yo the this that of at a an and is in for on to with which what how do i can does after be my it".split())
ALIASES=[
 ("hilo", "costura", "cosido", "pespunte", "puntada", "stitch", "thread", "seam"),
 ("cuero", "piel", "leather"),
 ("correa", "tira", "strap"),
 ("deshilachado", "fibra", "hebra", "frayed", "fibre", "strand"),
 ("brillo", "reflejo", "sheen", "highlight", "reflection"),
 ("pliegue", "valle", "fold", "drape"),
 ("trama", "entrelazado", "weave"),
 ("grafito", "lapiz", "graphite", "pencil"),
 ("poro", "hoyuelo", "crater", "pore", "dimple"),
 ("mate", "matte"),
 ("presion", "pressure"),
 ("vigente", "base", "control", "retained", "keep"),
]
CURRENT={"ULTIMA_VERSION.md","CHECKLIST_REVISION.md","REVISION_ACTUAL.md","CONTROL_CORREAS.md","CONTEXTO_DE_TANDA.md"}
CASE=DEFAULT_SCOPE+"ejemplos/cuenco/"
SKILL=DEFAULT_SCOPE+"skills/copiar-por-observacion/"
A=CASE+"pruebas/pie/correas/a/"
PROFILES={
 "correa-a": (
  ("estado vigente y control",A+"ULTIMA_VERSION.md","",("base","conservo")),
  ("pendientes y foco",A+"costuras/revision/REVISION_ACTUAL.md","",("verificadas","pendiente")),
  ("otras piezas y conjunto",CASE+"pruebas/pie/correas/conjunto/revision/CONTROL_CORREAS.md","",("foco","total")),
  ("regla de materiales",SKILL+"IDENTIFICAR_TEXTURAS.md","material-compuesto-en-una-misma-pieza--mixed-materials-on-one-part",("hilo","brillo")),
  ("criterio de corrección",SKILL+"RUBRICA_CORRESPONDENCIA_VISUAL.md","",("L2d","M3b","M2d","L2g")),
 ),
 "transferencia": (
  ("protocolo sin pistas",SKILL+"REVISION_AUTONOMA.md","cómo-comprobar-que-otro-agente-detecta-sin-ayuda",("fallos","críticos")),
  ("prueba de transferencia",SKILL+"PRUEBA_TRANSFERENCIA.md","",("inédita","independiente")),
  ("paquete y límites",SKILL+"GESTION_CONTEXTO.md","español",("paquete","contexto")),
 ),
}
EN_NEEDS={
    "estado vigente y control":"current status and baseline",
    "pendientes y foco":"remaining checks and focus",
    "otras piezas y conjunto":"other straps and shared junctions",
    "regla de materiales":"material rule",
    "criterio de corrección":"correction criteria",
    "protocolo sin pistas":"unassisted procedure",
    "prueba de transferencia":"transfer test",
    "paquete y límites":"packet and limits",
}
EN_ANCHORS={
    "material-compuesto-en-una-misma-pieza--mixed-materials-on-one-part":"mixed-materials-on-one-part",
    "cómo-comprobar-que-otro-agente-detecta-sin-ayuda":"how-to-verify-that-another-agent-detects-defects-without-help",
    "español":"work-packet",
}
ORIGINAL="https://github.com/vsalesa/books/blob/30e1717b7d28f7c264270852b6bb8d246e3332ad/ndi-mandino-11/ilustraciones/C08_CUENCO_PRUEBA_V1.png"

HEADING=re.compile(r"^(#{1,6})[ \t]+(.+?)\s*#*\s*$")
LINK=re.compile(r"(?<!!)\[[^\]\n]+\]\(([^\s()]+)\)")
REPO_RE=re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
SHA=re.compile(r"[a-f0-9]{40}")
def normalized(s):
    return "".join(x for x in unicodedata.normalize("NFKD",s.lower()) if not unicodedata.combining(x))
def terms(s):
    return [t for t in re.findall(r"[^\W_]+",normalized(s)) if (len(t)>1 or t.isdigit()) and t not in STOP]
def slug(s):
    return "".join(c for c in s.strip().lower().replace(" ","-") if c in "_-" or unicodedata.category(c)[0] in "LNM")
def blob_id(b):
    return sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def valid_scope(path):
    p=PurePosixPath(path)
    return path.startswith(DEFAULT_SCOPE) and path.endswith(".md") and not p.is_absolute() and ".." not in p.parts and not any(x.startswith(".") for x in p.parts)
ENGLISH_OLD_NAMES = {
    "EDITORS.en.md":"EDITORES_Y_PRESION.md",
    "PAINTING_TECHNIQUES.en.md":"TECNICAS_PICTORICAS.md",
    "TOOLS_AND_QUALITY.en.md":"HERRAMIENTAS_Y_CALIDAD.md",
    "WEB_REFERENCES.en.md":"REFERENCIAS_WEB.md",
}
def mirror_candidates(path):
    rel=path.removeprefix(DEFAULT_SCOPE)
    if rel in ("AUDITORIA_PORTABILIDAD.md","AUDITORIA_CHAT_A_SKILL.md"):
        return (DEFAULT_SCOPE+"es/archivo/AUDITORIA_PORTABILIDAD.md",DEFAULT_SCOPE+"archivo/AUDITORIA_PORTABILIDAD.md")
    if rel=="AGENTS.md":return (DEFAULT_SCOPE+"es/AGENTS.md",)
    if rel.startswith("ejemplos/"):return (DEFAULT_SCOPE+"es/"+rel,)
    if path.startswith(SKILL):
        leaf=path[len(SKILL):]
        lang="en" if leaf.endswith(".en.md") else "es"
        if lang=="en":leaf=ENGLISH_OLD_NAMES.get(leaf,leaf[:-6]+".md")
        sub="copiar-por-observacion/"+leaf
        return (DEFAULT_SCOPE+lang+"/skills/"+sub,DEFAULT_SCOPE+"skills/"+lang+"/"+sub)
    g="herramientas/buscador/"
    if rel.startswith(g) and rel[len(g):] in {"README.md","PLAN.md","EVALUACION.md"}:
        leaf=rel[len(g):]
        return (DEFAULT_SCOPE+"es/buscador/"+leaf,DEFAULT_SCOPE+"docs/es/buscador/"+leaf)
    if rel.startswith("wiki/") and "/" not in rel[5:]:
        return (DEFAULT_SCOPE+"es/"+rel,DEFAULT_SCOPE+"wiki/es/"+rel[5:])
    parts=rel.split("/",2)
    if len(parts)==3 and parts[0] in {"wiki","skills","docs"} and parts[1] in {"es","en"}:
        section,lang,leaf=parts
        return (DEFAULT_SCOPE+lang+"/"+(section+"/" if section!="docs" else "")+leaf,)
    return ()
def mirror_path(path,index):
    return next((candidate for candidate in mirror_candidates(path) if candidate in index),None)

MIRROR_ANCHORS = {
    "material-compuesto-en-una-misma-pieza--mixed-materials-on-one-part":"material-compuesto-en-una-misma-pieza",
    "español":"paquete-de-trabajo",
}

def mirrored_source(path,anchor,index):
    candidate=mirror_path(path,index)
    if candidate in index:return candidate,MIRROR_ANCHORS.get(anchor,anchor)
    return path,anchor

def classify(path):
    if PurePosixPath(path).name in CURRENT:return "current"
    if "/skills/" in path:return "rule"
    return "history"
FENCE=re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
LIST=re.compile(r"^ *(?:[-+*]|[0-9]+[.)])\s+")
TABLE=re.compile(r"^ {0,3}\|")
def heading_chunks(s):
    """Emit complete Markdown units, with section context and exact source lines.

    A text paragraph can wrap over multiple source lines. Structured blocks
    (lists, tables and fenced code) stay together. The index never truncates one;
    output-budget checks may return its exact source pointer instead.
    """
    lines=s.splitlines()
    title,anchor,seen="", "", {}
    stack=[]
    i=0
    while i<len(lines):
        line=lines[i]
        if not line.strip():
            i+=1
            continue
        if h:=HEADING.match(line):
            level=len(h[1]);label=h[2].strip()
            while stack and stack[-1][0]>=level:stack.pop()
            stack.append((level,label))
            title=" › ".join(x[1] for x in stack)
            stem=slug(label);amount=seen.get(stem,0);seen[stem]=amount+1
            anchor=stem if not amount else f"{stem}-{amount}"
            if i+1==len(lines) or next((HEADING.match(x) is not None for x in lines[i+1:] if x.strip()),True):
                yield title,anchor,i+1,i+1,line
            i+=1
            continue
        first=i;i+=1
        if f:=FENCE.match(line):
            while i<len(lines):
                end=FENCE.match(lines[i]);i+=1
                if end and end[1][0]==f[1][0] and len(end[1])>=len(f[1]) and not end[2].strip():break
        elif TABLE.match(line):
            while i<len(lines) and TABLE.match(lines[i]):i+=1
        elif LIST.match(line):
            while i<len(lines):
                nxt=lines[i]
                if not nxt.strip():
                    j=i+1
                    while j<len(lines) and not lines[j].strip():j+=1
                    if j<len(lines) and (LIST.match(lines[j]) or lines[j].startswith(("  ","\t"))):
                        i=j
                        continue
                    break
                if HEADING.match(nxt) and not nxt.startswith(" "):break
                if fence:=FENCE.match(nxt):
                    if not nxt.startswith(" "):break
                    i+=1
                    while i<len(lines):
                        end=FENCE.match(lines[i]);i+=1
                        if end and end[1][0]==fence[1][0] and len(end[1])>=len(fence[1]) and not end[2].strip():break
                    continue
                i+=1
        else:
            while i<len(lines) and lines[i].strip() and not any(p.match(lines[i]) for p in (HEADING,FENCE,TABLE,LIST)):
                i+=1
        yield title,anchor,first+1,i,"\n".join(lines[first:i])

def join_units(rows):
    out=[]
    prev=None
    for row in rows:
        if prev is not None:out.append("\n"*max(1,row["first"]-prev))
        out.append(row["body"]);prev=row["last"]
    return "".join(out)
def dump(x):return json.dumps(x,ensure_ascii=False,separators=(",",":"))
def fits(env,item,chars):
    return len(dump(env))+len(dump(item))+1<=chars

def link_target(path,raw):
    u=urlsplit(raw)
    if u.scheme or u.netloc:return None
    joined=posixpath.normpath(posixpath.join(posixpath.dirname(path),unquote(u.path))) if u.path else path
    if not valid_scope(joined) or (joined==path and not u.fragment):return None
    return joined,unquote(u.fragment)
def cue(query):
    """Auditable domain routes; route to source types, not answers."""
    s=normalized(query)
    rules=[
      ((r"\b(correa|strap|tira)\w*",r"\b(keep|retain|passed|base|vigente|ultima|descart|estado|version|checks)\w*"),
       ("a/ULTIMA_VERSION.md","CONTROL_CORREAS.md","REVISION_ACTUAL.md"),("control","diagnostico","retained","452")),
      ((r"\b(lona|cuero|piel|canvas|leather)\w*",r"\b(pelito|hebra|fibra|cosid|textur|material)\w*"),
       ("IDENTIFICAR_TEXTURAS.md","MATERIAL_TELA.md"),("hipotesis","trama","estructura","fibra")),
      ((r"\b(grafito|lapiz|graphite|pencil)\w*",r"\b(duro|hueco|grano|papel|reserv|hard|grain)\w*"),
       ("BUCLE_REVISION_VISUAL.md","TECNICAS_PICTORICAS.md"),("microrreservas","grafito","presion","grano")),
      ((r"\b(drape|cloth|clothfold|fold|manta|tela|mantel|pa[nñ]o|pliegue)\w*",),
       ("MATERIAL_TELA.md",),("fold","vale","valle","cuadrar","trama","weave","relieve")),
      ((r"\b(mate|matte|metal|plato|pewter)\w*",r"\b(fruta|reflejo|mancha|patina|naranja|fruit|reflection)\w*"),
       ("RUBRICA_CORRESPONDENCIA_VISUAL.md","IDENTIFICAR_TEXTURAS.md"),("c4d","m3b","reflejo","patina")),
      ((r"\b(limon|lemon|citrus)\w*",r"\b(hoyo|poro|salpica|cera|piel|pore|waxy)\w*"),
       ("BUCLE_REVISION_VISUAL.md","IDENTIFICAR_TEXTURAS.md"),("poro","poroso","satinado","reflejo")),
      ((r"\b(presion|pressure)\w*",r"\b(real|script|traz|tablet|stylus|certificar)\w*"),
       ("EDITORES_Y_PRESION.md","EDITORS.en.md"),("presion","pillow","stylus","synthetic")),
    ]
    for rx,paths,words in rules:
        if all(re.search(pattern,s) for pattern in rx):return paths,words
    return (),()

def evidence_status(text):
    s=normalized(text)
    negative=bool(re.search(r"descartad|no incorporad|no aceptad|not retained|reject|no se conserva|no pasa|no promocion",s))
    positive=bool(re.search(r"conserv|retenid|retained|preserv|verificad|sigue siendo|base de trabajo",s))
    if negative and positive:return "mixed"
    if negative:return "rejected_reported"
    if positive:return "retained_or_verified_reported"
    if "pendiente" in s or "pending" in s:return "pending_reported"
    return "not_stated"

class Database:
    def __init__(self,path):
        self.con=sqlite3.connect(path)
        self.con.row_factory=sqlite3.Row
        self.con.execute("PRAGMA foreign_keys=ON")
        self.con.executescript("""
        CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS docs(path TEXT PRIMARY KEY, blob TEXT NOT NULL, kind TEXT NOT NULL, lang TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS chunks(id INTEGER PRIMARY KEY, path TEXT NOT NULL REFERENCES docs ON DELETE CASCADE,
            heading TEXT, anchor TEXT, first INTEGER, last INTEGER, body TEXT, status TEXT);
        CREATE INDEX IF NOT EXISTS chunks_path ON chunks(path,anchor);
        CREATE VIRTUAL TABLE IF NOT EXISTS fts USING fts5(title, path_words, body, tokenize='unicode61 remove_diacritics 2');
        CREATE TABLE IF NOT EXISTS links(cid INTEGER REFERENCES chunks ON DELETE CASCADE,target TEXT,anchor TEXT, PRIMARY KEY(cid,target,anchor));
        """)
    def meta(self,key):
        row=self.con.execute("SELECT value FROM meta WHERE key=?",(key,)).fetchone()
        return row[0] if row else None
    def sync(self,repo,rev,index,get_blob):
        if not REPO_RE.fullmatch(repo) or not SHA.fullmatch(rev) or not index or any(not valid_scope(p) or not SHA.fullmatch(h) for p,h in index.items()):
            raise ValueError("Invalid or empty Markdown snapshot; current index unchanged.")
        if self.meta("repo") not in (None,repo):raise ValueError("Use a separate index for each repository.")
        present=index
        index={p:h for p,h in index.items() if mirror_path(p,present) is None}
        old={r[0]:r[1] for r in self.con.execute("SELECT path,blob FROM docs")}
        changed=[p for p in sorted(index) if old.get(p)!=index[p] or self.meta("retrieval_format")!=RETRIEVAL_FORMAT]
        removed=set(old)-index.keys()
        def fetch(p):
            b=get_blob(p)
            if blob_id(b)!=index[p]:raise ValueError(f"Git blob integrity failure: {p}")
            return p,b.decode('utf-8')
        with ThreadPoolExecutor(max_workers=10) as ex:
            fresh=dict(ex.map(fetch,changed))
        with self.con:
            for p in sorted(removed|set(changed)):
                self.con.execute("DELETE FROM fts WHERE rowid IN (SELECT id FROM chunks WHERE path=?)",(p,))
                self.con.execute("DELETE FROM docs WHERE path=?",(p,))
            for p,t in fresh.items():
                scope_parts = PurePosixPath(p.removeprefix(DEFAULT_SCOPE)).parts
                mirrored_en = bool(scope_parts and scope_parts[0]=="en") or (len(scope_parts)>2 and scope_parts[0] in {"wiki","skills","docs"} and scope_parts[1]=="en")
                lang="en" if mirrored_en or p.endswith(".en.md") else "es-or-shared"
                self.con.execute("INSERT INTO docs VALUES(?,?,?,?)",(p,index[p],classify(p),lang))
                for heading,anchor,first,last,body in heading_chunks(t):
                    cu=self.con.execute("INSERT INTO chunks(path,heading,anchor,first,last,body,status) VALUES(?,?,?,?,?,?,?)",
                                      (p,heading,anchor,first,last,body,evidence_status(body)))
                    cid=cu.lastrowid
                    self.con.execute("INSERT INTO fts(rowid,title,path_words,body) VALUES(?,?,?,?)",(cid,heading,re.sub(r"[_/.-]+"," ",p),body))
                    for raw in LINK.findall(body):
                        if (dest:=link_target(p,raw)):
                            self.con.execute("INSERT OR IGNORE INTO links VALUES(?,?,?)",(cid,*mirrored_source(*dest,index)))
            for legacy in sorted(removed):
                target=mirror_path(legacy,index)
                if target not in index:continue
                for cid,a in self.con.execute("SELECT cid,anchor FROM links WHERE target=?",(legacy,)).fetchall():
                    self.con.execute("INSERT OR IGNORE INTO links VALUES(?,?,?)",(cid,target,MIRROR_ANCHORS.get(a,a)))
                self.con.execute("DELETE FROM links WHERE target=?",(legacy,))
            self.con.executemany("INSERT OR REPLACE INTO meta VALUES(?,?)",[("repo",repo),("commit",rev),("retrieval_format",RETRIEVAL_FORMAT)])
        return len(changed),len(removed)
    def retrieve(self,query,mode="hybrid",limit=6,chars=6000,scope=DEFAULT_SCOPE,kind=None,lang=None,want_rev=None):
        rev=self.meta("commit");repo=self.meta("repo")
        if not rev or self.meta("retrieval_format")!=RETRIEVAL_FORMAT:
            raise ValueError("No current paragraph index. Sync a pinned Git snapshot first.")
        if want_rev and want_rev!=rev:raise ValueError(f"Stale index: {rev}; expected {want_rev}.")
        if not (400<=chars<=18000 and 1<=limit<=6) or not scope.startswith(DEFAULT_SCOPE) or ".." in PurePosixPath(scope).parts or len(query)>320:
            raise ValueError("Use 400–18000 output characters, at most six results and a drawing-school path; query <=320 chars.")
        q=list(dict.fromkeys(terms(query)))[:14]
        env={"commit":rev,"mode":mode,"status":"matches_not_sufficiency","items":[]}
        if set(q)&{"equipo","mac","ordenador","dispositivo","computer","device"} and set(q)&{"obsidian","plugins","installed","instalados"}:
            env["status"]="outside_corpus"
            return env
        if not q:
            env["status"]="no_match"
            return env
        add=[]; wordset=set(q); preferred,route_words=cue(query) if mode=="hybrid" else ((),())
        if mode=="hybrid":
            for group in ALIASES:
                if wordset.intersection(group):
                    add.extend(word for word in group if word not in wordset)
            add=list(dict.fromkeys([*route_words,*add]))[:24]
        expr=" OR ".join('"'+x+'"' for x in q+add)
        f=" AND substr(c.path,1,length(?))=?";params=[scope,scope]
        if kind:f+=" AND d.kind=?";params.append(kind)
        if lang:f+=" AND d.lang=?";params.append(lang)
        w="bm25(fts)" if mode=="fts" else "bm25(fts,4.0,2.0,1.0)"
        cols="c.*,d.blob,d.kind,d.lang"
        hits=list(self.con.execute(f"""SELECT {cols},{w} AS rank FROM fts JOIN chunks c ON c.id=fts.rowid JOIN docs d USING(path)
                                    WHERE fts MATCH ? {f} ORDER BY rank,c.path,c.first,c.id LIMIT 110""",[expr,*params]))
        if mode=="hybrid":
            if preferred:
                # Reserve candidate recall for explicitly relevant source roles; do not make up evidence.
                extra=[]
                for name in preferred:
                    extra.extend(self.con.execute(f"""SELECT {cols},{w} AS rank FROM fts
                        JOIN chunks c ON c.id=fts.rowid JOIN docs d USING(path)
                        WHERE fts MATCH ? AND substr(c.path,-length(?))=? {f}
                        ORDER BY rank,c.first LIMIT 18""",[expr,name,name,*params]))
                hits=list({r["id"]:r for r in hits+extra}.values())
            def score(r):
                title=set(terms(r["heading"]+" "+PurePosixPath(r["path"]).stem.replace("_"," ")))
                seen=set(terms(r["body"]))|title
                exact=len(wordset&seen); heading=len(wordset&title)
                current=any(x in wordset for x in ("actual","pendiente","latest","vigente","keep","base","ultima","ultimos","version","status","checks"))
                source_rank=next((i for i,x in enumerate(preferred) if r["path"].endswith(x)),None)
                route_score=0 if source_rank is None else 13-source_rank*4+len(set(route_words)&seen)*1.25
                return (route_score+exact*2.7+heading*1.35+(2.6 if current and r["kind"]=="current" else 0)+min(20,-r["rank"])*.23)
            hits.sort(key=lambda r:(-score(r),r["rank"],r["path"],r["first"],r["id"]))
        def selection(rows,max_n):
            counts={};seen=set();out=[]
            for row in rows:
                key=(row["path"],row["anchor"])
                if key in seen or counts.get(row["path"],0)>=2:continue
                seen.add(key);counts[row["path"]]=counts.get(row["path"],0)+1;out.append(row)
                if len(out)==max_n:break
            return out
        base_n=max(1,limit-2) if mode=="hybrid" and limit>=3 else limit
        direct=selection(hits,base_n)
        ordered=[(r,"text",None) for r in direct]
        used={r["path"] for r in direct}
        if mode=="hybrid" and direct and len(ordered)<limit:
            # One explicit hop from each candidate; only within the same pinned corpus.
            for seed in direct[:3]:
                for dest in self.con.execute(f"""SELECT {cols},l.anchor AS wanted FROM links l
                          JOIN chunks c ON (c.path=l.target AND (l.anchor='' OR c.anchor=l.anchor)) JOIN docs d ON d.path=c.path
                          WHERE l.cid=? AND c.path<>? {f}
                          ORDER BY CASE d.kind WHEN 'rule' THEN 0 WHEN 'current' THEN 1 ELSE 2 END,
                                   CASE WHEN l.anchor<>'' THEN 0 ELSE 1 END,c.path,c.first,c.id LIMIT 40""",[seed["id"],seed["path"],*params]):
                    if dest["path"] in used:continue
                    ordered.append((dest,"link",seed["path"]));used.add(dest["path"]);break
                if len(ordered)>=min(limit,len(direct)+2):break
        covered={r["id"] for r,_,_ in ordered}
        for r in selection(hits,limit):
            if r["id"] not in covered:ordered.append((r,"text",None))
        def payload(r,how,parent,body):
            return {"path":r["path"],"heading":r["heading"],"kind":r["kind"],"status":r["status"],"source":how,
                    **({"via":parent} if parent else {}),
                    "url":f"https://github.com/{repo}/blob/{rev}/{quote(r['path'],safe='/')}#L{r['first']}-L{r['last']}","text":body}
        for r,how,parent in ordered:
            if len(env["items"])>=limit:break
            item=payload(r,how,parent,r["body"])
            if not fits(env,item,chars):
                item=payload(r,how,parent,"")
                item["content_status"]="source_required_budget"
                env["status"]="requires_source_read"
            if fits(env,item,chars):
                env["items"].append(item)
        if not env["items"] and env["status"]!="requires_source_read":env["status"]="no_match"
        assert len(dump(env))<=chars
        return env
    def open_source(self,path,rev,first=None,last=None,chars=16000,loader=None):
        """Read pinned raw Markdown directly and verify it against the reference index."""
        repo=self.meta("repo")
        if not SHA.fullmatch(rev) or rev!=self.meta("commit") or not valid_scope(path):
            raise ValueError("Pinned commit and known in-scope Markdown path required.")
        row=self.con.execute("SELECT blob FROM docs WHERE path=?",(path,)).fetchone()
        if not row:
            raise ValueError("This path is not a canonical Markdown file in the pinned snapshot.")
        if not 400<=chars<=18000 or (first is not None and (first<1 or last is None or last<first)) or (first is None and last is not None):
            raise ValueError("Use both --from-line and --to-line for a range, and 400–18000 output characters.")
        data=loader(path) if loader else read_url(f"https://raw.githubusercontent.com/{repo}/{rev}/{quote(path,safe='/')}")
        if blob_id(data)!=row["blob"]:raise ValueError("Git blob integrity failure for raw source.")
        raw=data.decode("utf-8")
        url=f"https://github.com/{repo}/blob/{rev}/{quote(path,safe='/')}"
        if first is not None:
            lines=raw.splitlines(keepends=True)
            if last>len(lines):raise ValueError("Line range extends past the source.")
            raw="".join(lines[first-1:last]);url+=f"#L{first}-L{last}"
        out={"path":path,"commit":rev,"url":url,"status":"raw_source_hash_verified","text":raw}
        if len(dump(out))>chars:
            out["status"]="source_required_budget";out["text"]=""
        return out
    def export_qmd(self,directory,repo,rev,index,get_blob):
        """Materialize only canonical Markdown in an owned, refreshable scratch tree."""
        trusted=dict(self.con.execute("SELECT path,blob FROM docs"))
        indexed={p:h for p,h in index.items() if mirror_path(p,index) is None}
        if not trusted or rev!=self.meta("commit") or repo!=self.meta("repo") or trusted!=indexed:
            raise ValueError("Sync FTS from this exact Git snapshot before exporting QMD.")
        root=Path(directory)
        if not root.is_absolute() or root.is_symlink():raise ValueError("Use a dedicated absolute QMD corpus directory.")
        marker=root/".rag-qmd-corpus.json"
        old={}
        if root.exists():
            if not root.is_dir():raise ValueError("QMD corpus destination is not a directory.")
            found=list(root.rglob("*"))
            if found:
                if marker.is_symlink() or not marker.is_file():
                    raise ValueError("Refusing to overwrite an unowned QMD corpus directory.")
                manifest=json.loads(marker.read_text())
                old=manifest.get("blobs")
                if manifest.get("repository")!=repo or not isinstance(old,dict) or any(
                    not valid_scope(p) or not isinstance(h,str) or not SHA.fullmatch(h) for p,h in old.items()
                ):raise ValueError("Invalid owned QMD corpus manifest.")
                actual={}
                for item in found:
                    if item.is_symlink():raise ValueError("A QMD corpus cannot include symlinks.")
                    if item.is_file() and item!=marker:
                        rel=item.relative_to(root).as_posix()
                        if not valid_scope(DEFAULT_SCOPE+rel) or DEFAULT_SCOPE+rel not in old:
                            raise ValueError("Refusing to overwrite unrelated files in the QMD corpus.")
                        actual[DEFAULT_SCOPE+rel]=blob_id(item.read_bytes())
                    elif not item.is_dir() and item!=marker:
                        raise ValueError("Unsupported file in QMD corpus.")
                if actual!=old:raise ValueError("QMD corpus has unverified local edits. Use a new directory.")
        changed=sorted(p for p,h in trusted.items() if old.get(p)!=h)
        removed=sorted(old.keys()-trusted.keys())
        data={}
        for p in changed:
            b=get_blob(p)
            if blob_id(b)!=trusted[p]:raise ValueError("Git blob integrity failure while exporting QMD.")
            data[p]=b
        root.mkdir(parents=True,exist_ok=True)
        for p,b in data.items():
            f=root/p.removeprefix(DEFAULT_SCOPE);f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
        for p in removed:(root/p.removeprefix(DEFAULT_SCOPE)).unlink()
        marker.write_text(dump({"repository":repo,"commit":rev,"blobs":trusted}),encoding="utf-8")
        return len(changed),len(removed)
    def semantic_candidates(self,query,qmd,scope=DEFAULT_SCOPE,kind=None,lang=None):
        """QMD 2.9 supplies pointers only; all cited text comes from this Git snapshot."""
        if not qmd:
            return "qmd_not_configured",[]
        rev=self.meta("commit")
        if rev!=qmd.get("rev"):
            return "stale_or_unverified_qmd_index",[]
        collection=qmd.get("collection","drawing")
        if not re.fullmatch(r"[a-zA-Z0-9_-]+",collection):
            return "qmd_invalid_configuration",[]
        try:
            exe=Path(qmd["exe"])
            db=Path(qmd["db"])
            model=Path(qmd["model"])
            if not all(p.is_absolute() and p.is_file() for p in (exe,db,model)):
                return "qmd_invalid_configuration",[]
            with model.open("rb") as f:
                if f.read(4)!=b"GGUF":return "qmd_invalid_local_model",[]
        except (KeyError,TypeError,OSError):
            return "qmd_invalid_configuration",[]
        corpus=dict(self.con.execute("SELECT path,blob FROM docs"))
        # A published QMD snapshot uses the model's canonical public ID,
        # not a staging host path. Admit it only with exact local model bytes.
        model_id=str(model)
        portable_id="hf:ggml-org/embeddinggemma-300M-GGUF/embeddinggemma-300M-Q8_0.gguf"
        portable_name="hf_ggml-org_embeddinggemma-300M-Q8_0.gguf"
        cache_root=db.parent/"cache"
        try:
            with sqlite3.connect(db.as_uri()+"?mode=ro",uri=True) as con:
                raw_ids={r[0] for r in con.execute("SELECT DISTINCT model FROM content_vectors")}
            if raw_ids=={portable_id}:
                from hashlib import sha256
                cache_model=cache_root/"qmd"/"models"/portable_name
                if cache_model.resolve()!=model.resolve():
                    return "qmd_portable_model_missing_from_local_cache",[]
                with model.open("rb") as f:
                    digest=sha256()
                    for block in iter(lambda:f.read(1024*1024),b""):digest.update(block)
                    if digest.hexdigest()!="b5ce9d77a3fc4b3b39ccb5643c36777911cc4eb46a66962eadfa3f5f60490d63":
                        return "qmd_portable_model_checksum_mismatch",[]
                model_id=portable_id
        except (OSError,ValueError,sqlite3.Error):
            return "qmd_invalid_configuration",[]
        def verified():
            """Bind the entire active QMD collection byte-for-byte, not by an index label."""
            with sqlite3.connect(db.as_uri()+"?mode=ro",uri=True) as con:
                rows=list(con.execute("""
                    SELECT d.path,c.doc,d.hash FROM documents d JOIN content c USING(hash)
                    WHERE collection=? AND active=1
                    """,(collection,)))
                indexed={DEFAULT_SCOPE+p:blob_id(body.encode("utf-8")) for p,body,_ in rows}
                if len(rows)!=len(indexed) or indexed!=corpus:
                    return False
                # A lexical-only or partly embedded collection must not claim semantic recall.
                vectors=dict(con.execute("""
                    SELECT v.hash,count(*) FROM content_vectors v
                    WHERE v.model=? GROUP BY v.hash
                    HAVING count(*)=max(total_chunks) AND min(seq)=0 AND max(seq)+1=count(*)
                    """,(model_id,)))
                return all(h in vectors for _,_,h in rows)
        try:
            if not verified():return "stale_or_unverified_qmd_index",[]
            sentence=" ".join(query.split())
            if not sentence:return "qmd_no_candidates",[]
            env=dict(os.environ,INDEX_PATH=str(db),QMD_EMBED_MODEL=model_id,
                     XDG_CACHE_HOME=str(db.parent/"cache"),
                     QMD_CONFIG_DIR=str(qmd.get("config") or db.parent/"cfg"))
            argv=[str(exe),"query",f"lex: {sentence}\nvec: {sentence}","--no-rerank","--no-gpu",
                  "--json","-n","6","--line-numbers","-c",collection]
            proc=subprocess.run(argv,env=env,capture_output=True,text=True,timeout=30,check=False)
            if proc.returncode or len(proc.stdout)>150000:
                return "qmd_failed_use_direct_source",[]
            result=json.loads(proc.stdout)
            if not isinstance(result,list) or not verified():
                return "stale_or_unverified_qmd_index",[]
        except (OSError,ValueError,TypeError,sqlite3.Error,subprocess.TimeoutExpired):
            return "qmd_failed_use_direct_source",[]
        found=[];seen=set()
        repo=self.meta("repo")
        for raw in result[:6]:
            if not isinstance(raw,dict) or not isinstance(raw.get("file"),str):
                continue
            u=urlsplit(raw["file"])
            if u.scheme!="qmd" or u.netloc!=collection:
                continue
            path=DEFAULT_SCOPE+unquote(u.path.removeprefix("/"))
            if path not in corpus or not path.startswith(scope) or not valid_scope(path):
                continue
            line=raw.get("line")
            if type(line) is not int or line<1:
                continue
            r=self.con.execute("""SELECT c.*,d.kind,d.lang FROM chunks c JOIN docs d USING(path)
                  WHERE c.path=? AND c.first<=? AND c.last>=? ORDER BY c.first LIMIT 1""",(path,line,line)).fetchone()
            locator="exact_line"
            if not r:
                # The CLI frequently reports the section heading or its blank separator.
                # Reopen the nearest following whole paragraph, but disclose the shift.
                r=self.con.execute("""SELECT c.*,d.kind,d.lang FROM chunks c JOIN docs d USING(path)
                     WHERE c.path=? AND c.first>? AND c.first<=? ORDER BY c.first LIMIT 1""",(path,line,line+3)).fetchone()
                locator="following_paragraph"
            if not r or (kind and r["kind"]!=kind) or (lang and r["lang"]!=lang) or r["id"] in seen:
                continue
            seen.add(r["id"])
            found.append({"path":path,"heading":r["heading"],"kind":r["kind"],
                          "status":r["status"],"source":"qmd_candidate_reopened","locator":locator,
                          "url":f"https://github.com/{repo}/blob/{rev}/{quote(path,safe='/')}#L{r['first']}-L{r['last']}","text":r["body"]})
        return ("qmd_candidates" if found else "qmd_no_candidates"),found
    def cascade(self,query,mode="hybrid",limit=6,chars=6000,scope=DEFAULT_SCOPE,
                kind=None,lang=None,want_rev=None,qmd=None,require_paths=(),semantic=False):
        if not want_rev or not SHA.fullmatch(want_rev):
            raise ValueError("A cascade needs an explicit full --expect-commit.")
        if len(require_paths)>5 or any(not valid_scope(p) or not p.startswith(scope) for p in require_paths):
            raise ValueError("At most five required Markdown paths within the requested scope.")
        out=self.retrieve(query,mode,limit,chars,scope,kind,lang,want_rev)
        out["mode"]="cascade"
        if out["status"]=="outside_corpus":return out
        available={r["path"] for r in out["items"] if r["text"]}
        missing=sorted(set(require_paths)-available)
        if not semantic and not missing and out["status"]!="no_match":
            if len(dump(out))<=chars:return out
        fallback,found=self.semantic_candidates(query,qmd,scope,kind,lang)
        out["status"]="requires_source_read";out["fallback"]=fallback
        # Always expose outstanding requirements, even when QMD finds the same path.
        if missing:
            repo=self.meta("repo")
            snapshot_paths={r[0] for r in self.con.execute("SELECT path FROM docs")}
            out["required_source_review"]=[
                {"path":p,"url":f"https://github.com/{repo}/blob/{want_rev}/{quote(p,safe='/')}",
                 "exists_in_snapshot":p in snapshot_paths}
                for p in missing
            ]
        while len(dump(out))>chars and out["items"]:out["items"].pop()
        if len(dump(out))>chars:
            return {"commit":want_rev,"mode":"cascade","status":"requires_source_read",
                    "fallback":"output_budget","items":[]}
        seen={x["url"] for x in out["items"]}
        if semantic or missing:
            # Leave one result slot open for supplementary evidence when explicitly needed.
            if found and len(out["items"])==limit:out["items"].pop()
        for item in found:
            if len(out["items"])>=limit:break
            if item["url"] in seen:continue
            if not fits(out,item,chars):
                item={**item,"text":"","content_status":"source_required_budget"}
            if fits(out,item,chars):out["items"].append(item)
        assert len(dump(out))<=chars
        return out
    def decision(self,query,profile,want_rev=None,chars=16000,qmd=None,lang="es"):
        rev=self.meta("commit");repo=self.meta("repo")
        if not rev or self.meta("retrieval_format")!=RETRIEVAL_FORMAT or (want_rev and want_rev!=rev):
            raise ValueError("Current pinned paragraph index is required.")
        if profile not in PROFILES or lang not in ("es","en") or not 2400<=chars<=18000 or len(query)>320:
            raise ValueError("Known decision profile, query <=320 chars and budget 2400–18000 required.")
        q=set(terms(query))
        slots=PROFILES[profile]
        out={"commit":rev,"profile":profile,"lang":lang,"status":"requires_review","missing":[],
             "guard":"Retrieved sources are not approval. If any requirement is missing, cannot infer the decision. Verify the cited evidence and inspect original and candidate when the decision is visual.",
             "items":[]}
        dump=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
        pointers=[]
        omitted=False
        available={r[0] for r in self.con.execute("SELECT path FROM docs")}
        for label,path,anchor,keys in slots:
            need=EN_NEEDS[label] if lang=="en" else label
            tail=path.removeprefix(DEFAULT_SCOPE)
            localized=DEFAULT_SCOPE+lang+"/"+tail
            family="ejemplos/cuenco/" if path.startswith(CASE) else "skills/copiar-por-observacion/"
            has_mirror=any(x.startswith(DEFAULT_SCOPE+locale+"/"+family) for x in available for locale in ("es","en"))
            if lang=="en":
                anchor=EN_ANCHORS.get(anchor,anchor)
            if localized in available:
                path=localized
                if lang=="es":anchor=MIRROR_ANCHORS.get(anchor,anchor)
            elif has_mirror:
                path=localized # The required translation is absent; do not read another language.
            elif lang=="es":
                path,anchor=mirrored_source(path,anchor,available)
            else:
                leaf=PurePosixPath(tail).name
                old_name=next((k for k,v in ENGLISH_OLD_NAMES.items() if v==leaf),leaf[:-3]+".en.md")
                old=path.rsplit("/",1)[0]+"/"+old_name
                prior=DEFAULT_SCOPE+"skills/en/copiar-por-observacion/"+leaf
                if path.startswith(SKILL) and prior in available:path=prior
                elif path.startswith(SKILL) and old in available:path=old
                else:
                    # Historical pre-migration path may be inspected manually, not promoted as English content.
                    shown=path if path.startswith(CASE) and path in available else localized
                    pointer={"need":need,"path":shown,
                             "url":f"https://github.com/{repo}/blob/{rev}/{quote(shown,safe='/')}",
                             "content_status":"english_translation_missing"}
                    out["missing"].append(need+" (English translation)")
                    pointers.append(pointer)
                    if fits(out,pointer,chars-120):out["items"].append(pointer)
                    else:omitted=True
                    continue
            rows=list(self.con.execute("SELECT * FROM chunks WHERE path=? AND (?='' OR anchor=?) ORDER BY first,id",(path,anchor,anchor)))
            if not rows:
                out["missing"].append(need)
                pointer={"need":need,"path":path,
                         "url":f"https://github.com/{repo}/blob/{rev}/{quote(path,safe='/')}"+("#"+quote(anchor) if anchor else ""),
                         "content_status":"verify_required_canonical_source"}
                pointers.append(pointer)
                if fits(out,pointer,chars-120):out["items"].append(pointer)
                else:omitted=True
                continue
            # Keep authoritative state anchored at the top, rather than a historical footer.
            if label.startswith(("estado vigente","otras piezas y conjunto","pendientes y foco")):
                r=rows[0]
            else:
                fixed=set(sum((terms(k) for k in keys),[]))
                def strength(x):
                    words=set(terms(x["body"]+" "+x["heading"]))
                    return (len(words&fixed)*4+len(words&q),-x["first"],-x["id"])
                r=max(rows,key=strength)
            # Include the complete named section or current header section,
            # even if it is now made of several separately indexed paragraphs.
            focus=[x for x in rows if x["anchor"]==r["anchor"]] if anchor or label.startswith(
                ("estado vigente","otras piezas y conjunto","pendientes y foco")) else [r]
            url=f"https://github.com/{repo}/blob/{rev}/{quote(path,safe='/')}#L{focus[0]['first']}-L{focus[-1]['last']}"
            text=join_units(focus)
            item={"need":need,"path":path,"url":url,"status_reported":evidence_status(text),"text":text}
            if label=="otras piezas y conjunto":
                item["subparts"]=[]
                sections=(("A","a--delantera"),("B","b--empeine"),("C","c--tobillo"),
                          ("D","d--lateral-del-talón"),("uniones compartidas","uniones-compartidas"))
                if lang=="en":
                    sections=(("A","a--front"),("B","b--instep"),("C","c--ankle"),
                              ("D","d--heel-side"),("shared junctions","shared-junctions"))
                for part,section in sections:
                    blocks=[b for b in rows if b["anchor"]==section]
                    if not blocks:
                        out["missing"].append(f"{need}: {part}")
                        continue
                    subtext=join_units(blocks)
                    item["subparts"].append({"part":part,"text":subtext,"status_reported":evidence_status(subtext),
                            "url":f"https://github.com/{repo}/blob/{rev}/{quote(path,safe='/')}#L{blocks[0]['first']}-L{blocks[-1]['last']}"})
            if label=="criterio de corrección":
                request=normalized(query)
                ids=["L2d","M3b"] if re.search(r"giro|degradad|brillo|desgas|leather|cuero",request) else []
                if re.search(r"hilo|cosi|costur|thread|seam",request) or not ids:ids.extend(["M2d","L2g"])
                exact=[]
                for rid in ids:
                    hit=next(((rr,l,rr["first"]+i) for rr in rows for i,l in enumerate(rr["body"].splitlines()) if l.startswith(f"| {rid} |")),None)
                    if hit:
                        rr,l,line=hit
                        exact.append({"id":rid,"text":l,"url":f"https://github.com/{repo}/blob/{rev}/{quote(path,safe='/')}#L{line}-L{line}"})
                    else:out["missing"].append(f"{'criterion' if lang=='en' else 'criterio'} {rid}")
                item["criteria"]=exact
                item["text"]="Use the exact cited rubric rows; weights are source values, not results."
            if profile=="correa-a" and label.startswith("estado vigente"):
                # The latest page records one named comparative JPG.
                m=re.search(r"\]\(([^\s)]+\.(?:jpg|jpeg|png))\)",text,re.I)
                cp=posixpath.normpath(posixpath.join(posixpath.dirname(path),unquote(m[1]))) if m else ""
                if (cp.startswith(CASE) or cp.startswith(DEFAULT_SCOPE+"common/ejemplos/cuenco/")) and not urlsplit(m[1]).scheme:
                    out["visual"]={"original":ORIGINAL,
                                   "study":f"https://github.com/{repo}/blob/{rev}/{quote(cp,safe='/')}",
                                   "verified_by_index":False}
                else:out["missing"].append("visual trial link" if lang=="en" else "enlace a la prueba visual")
            pointer={k:item[k] for k in ("need","path","url","status_reported")}
            pointer["content_status"]="source_required_budget"
            locators={str(part.get("part",part.get("id"))):urlsplit(part["url"]).fragment
                      for part in item.get("subparts",[])+item.get("criteria",[])}
            if locators:pointer["locators"]=locators
            pointers.append(pointer)
            if len(dump(out))+len(dump(item))+1>chars-100:
                out["missing"].append(need+" (budget)")
                if fits(out,pointer,chars-120):out["items"].append(pointer)
                else:omitted=True
                continue
            out["items"].append(item)
        if out["missing"]:
            out["status"]="missing_context"
            if qmd and any(not x.endswith(" (budget)") for x in out["missing"]):
                fallback,found=self.semantic_candidates(query,qmd,lang="en" if lang=="en" else "es-or-shared")
                if len(dump(out))+100<chars:
                    out["fallback"]=fallback;out["supplemental_candidates"]=[]
                    for item in found[:2]:
                        # Supplemental pointers cannot discharge a mandatory slot.
                        candidate={k:item[k] for k in ("path","heading","url","source")}
                        if len(dump(out))+len(dump(candidate))+1<=chars:
                            out["supplemental_candidates"].append(candidate)
        elif profile=="correa-a":out["status"]="requires_visual_review"
        # Never sacrifice mandatory locators for inline prose or repeated URL bases.
        if omitted or len(dump(out))>chars:
            compact={k:out[k] for k in ("commit","profile","lang")}
            compact.update(status="missing_context", mode="source_pointers",
                           source_base=f"https://raw.githubusercontent.com/{repo}/{rev}/",
                           missing=[x for x in out["missing"] if not x.endswith(" (budget)")],
                           guard="Open raw Markdown: source_base + source. Review locator when present. Cannot infer.",
                           items=[])
            for pointer in pointers:
                entry={"need":pointer["need"],"source":quote(pointer["path"],safe="/"),
                       "content_status":pointer["content_status"]}
                locator=urlsplit(pointer["url"]).fragment
                if locator:entry["locator"]=locator
                if "locators" in pointer:entry["locators"]=pointer["locators"]
                compact["items"].append(entry)
            if "visual" in out and len(dump({**compact,"visual":out["visual"]}))<=chars:
                compact["visual"]=out["visual"]
            if len(dump(compact))>chars:
                compact["budget_exceeded_to_preserve_required_pointers"]=True
            return compact
        return out
def read_url(url):
    for i in range(3):
        try:
            with urlopen(url,timeout=22) as r:return r.read()
        except OSError:
            if i==2:raise
            time.sleep(i+1)
def remote(repo,rev):
    if not REPO_RE.fullmatch(repo) or not SHA.fullmatch(rev):raise ValueError("Use maintainer/repo and a full 40-character commit SHA.")
    t=json.loads(read_url(f"https://api.github.com/repos/{repo}/git/trees/{rev}?recursive=1"))
    if t["truncated"]:raise ValueError("Git tree incomplete; refusing to discard old documents.")
    return rev,{x["path"]:x["sha"] for x in t["tree"] if x["type"]=="blob" and x["mode"] in {"100644","100755"} and valid_scope(x["path"])},lambda p:read_url(f"https://raw.githubusercontent.com/{repo}/{rev}/{quote(p,safe='/')}")
def local(root,ref):
    def git(*args):
        return subprocess.check_output(["git","-C",str(root),*args],stderr=subprocess.PIPE)
    rev=git("rev-parse","--verify","--end-of-options",ref+"^{commit}").decode().strip()
    out={}
    for line in git("ls-tree","-rz","--full-tree",rev,"--",DEFAULT_SCOPE).split(b"\0"):
        if not line:continue
        first,p=line.decode().split("\t",1);mode,kind,h=first.split()
        if kind=="blob" and mode in {"100644","100755"} and valid_scope(p):out[p]=h
    return rev,out,lambda p:git("show",f"{rev}:{p}")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db",type=Path,required=True)
    s=p.add_subparsers(dest="action",required=True)
    u=s.add_parser("sync");g=u.add_mutually_exclusive_group(required=True);g.add_argument("--remote");g.add_argument("--clone",type=Path);u.add_argument("--ref",required=True);u.add_argument("--citation-repo",default=DEFAULT_REPO)
    r=s.add_parser("search");r.add_argument("query");r.add_argument("--mode",choices=["fts","hybrid"],default="hybrid");r.add_argument("--limit",type=int,default=5);r.add_argument("--chars",type=int,default=6000);r.add_argument("--scope",default=DEFAULT_SCOPE);r.add_argument("--kind",choices=["current","rule","history"]);r.add_argument("--lang",choices=["en","es-or-shared"]);r.add_argument("--expect-commit")
    v=s.add_parser("decision");v.add_argument("query");v.add_argument("--profile",choices=PROFILES,required=True);v.add_argument("--chars",type=int,default=16000);v.add_argument("--expect-commit",required=True)
    v.add_argument("--lang",choices=("es","en"),default="es")
    raw=s.add_parser("source")
    raw.add_argument("--path",required=True)
    raw.add_argument("--expect-commit",required=True)
    raw.add_argument("--from-line",type=int)
    raw.add_argument("--to-line",type=int)
    raw.add_argument("--chars",type=int,default=16000)
    raw.add_argument("--clone",type=Path)
    exp=s.add_parser("qmd-export")
    exp.add_argument("--clone",type=Path,required=True)
    exp.add_argument("--expect-commit",required=True)
    exp.add_argument("--directory",type=Path,required=True)
    c=s.add_parser("cascade")
    c.add_argument("query")
    c.add_argument("--scope",default=DEFAULT_SCOPE)
    c.add_argument("--kind",choices=["current","rule","history"])
    c.add_argument("--lang",choices=["en","es-or-shared"])
    c.add_argument("--limit",type=int,default=5)
    c.add_argument("--chars",type=int,default=6000)
    c.add_argument("--expect-commit",required=True)
    c.add_argument("--require-path",action="append",default=[])
    c.add_argument("--semantic-fallback",action="store_true",help="Explicitly request a semantic second pass for a paraphrase or language mismatch.")
    for sub in (c,v):
        sub.add_argument("--qmd-bin",type=Path)
        sub.add_argument("--qmd-db",type=Path)
        sub.add_argument("--qmd-model",type=Path)
        sub.add_argument("--qmd-commit")
        sub.add_argument("--qmd-collection",default="drawing")
        sub.add_argument("--qmd-config-dir",type=Path)
    a=p.parse_args()
    qmd=None
    if a.action in ("decision","cascade"):
        options=(a.qmd_bin,a.qmd_db,a.qmd_model,a.qmd_commit)
        if any(options) and not all(options):
            p.error("Supply --qmd-bin, --qmd-db, --qmd-model and --qmd-commit together.")
        if all(options):
            qmd=dict(exe=a.qmd_bin,db=a.qmd_db,model=a.qmd_model,rev=a.qmd_commit,collection=a.qmd_collection,config=a.qmd_config_dir)
    db=Database(a.db)
    try:
        if a.action=="sync":
            rev,index,fn=remote(a.remote,a.ref) if a.remote else local(a.clone,a.ref)
            updated,removed=db.sync(a.remote or a.citation_repo,rev,index,fn)
            print(json.dumps({"commit":rev,"documents":db.con.execute("SELECT count(*) FROM docs").fetchone()[0],"updated":updated,"removed":removed}))
        elif a.action=="source":
            data=None
            if a.clone:
                rev,index,data=local(a.clone,a.expect_commit)
                if rev!=a.expect_commit or a.path not in index:raise ValueError("Pinned source missing from clone.")
            sys.stdout.write(dump(db.open_source(a.path,a.expect_commit,a.from_line,a.to_line,a.chars,data)))
        elif a.action=="qmd-export":
            rev,index,data=local(a.clone,a.expect_commit)
            if rev!=a.expect_commit:raise ValueError("A QMD export requires a full --expect-commit.")
            changed,removed=db.export_qmd(a.directory,db.meta("repo"),rev,index,data)
            print(dump({"commit":rev,"updated":changed,"removed":removed}))
        elif a.action=="decision":
            sys.stdout.write(json.dumps(db.decision(a.query,a.profile,a.expect_commit,a.chars,qmd,a.lang),ensure_ascii=False,separators=(",",":")))
        elif a.action=="cascade":
            out=db.cascade(a.query,limit=a.limit,chars=a.chars,scope=a.scope,kind=a.kind,lang=a.lang,
                           want_rev=a.expect_commit,qmd=qmd,require_paths=a.require_path,semantic=a.semantic_fallback)
            sys.stdout.write(dump(out))
        else:
            out=db.retrieve(a.query,a.mode,a.limit,a.chars,a.scope,a.kind,a.lang,a.expect_commit)
            sys.stdout.write(json.dumps(out,ensure_ascii=False,separators=(",",":")))
    except (ValueError,OSError,subprocess.CalledProcessError) as exc:p.error(str(exc))
    finally:db.con.close()
if __name__=="__main__":main()
