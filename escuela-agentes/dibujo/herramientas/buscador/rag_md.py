#!/usr/bin/env python3
"""Citeable, bounded Markdown retrieval for the drawing school (stdlib + SQLite FTS5)."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1
import json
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
MAX_CHUNK=1600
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
        return (DEFAULT_SCOPE+"archivo/AUDITORIA_PORTABILIDAD.md",)
    if rel=="AGENTS.md":return (DEFAULT_SCOPE+"es/AGENTS.md",)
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
def heading_chunks(s):
    """Emit (heading trail, anchor, start line, last line, excerpt)."""
    title,anchor,parts,fences,seen="", "", [],None,{}
    stack=[]
    def pack(seq,name,a):
        buf=[];size=0;begin=end=0
        for line,value in seq:
            for j in range(0,max(1,len(value)),MAX_CHUNK-1):
                piece=value[j:j+MAX_CHUNK-1]
                if buf and size+len(piece)+1>MAX_CHUNK:
                    out="\n".join(buf).strip()
                    if out:yield name,a,begin,end,out
                    buf=[];size=0
                if not buf:begin=line
                end=line;buf.append(piece);size+=len(piece)+1
        out="\n".join(buf).strip()
        if out:yield name,a,begin,end,out
    for i,line in enumerate(s.splitlines(),1):
        block=re.match(r"^\s*(```+|~~~+)",line)
        if block:
            c=block[1][0]
            if fences is None:fences=c
            elif c==fences:fences=None
        h=HEADING.match(line) if not fences else None
        if h:
            yield from pack(parts,title,anchor)
            level=len(h[1]);label=h[2].strip()
            while stack and stack[-1][0]>=level:stack.pop()
            stack.append((level,label))
            title=" › ".join(x[1] for x in stack)
            stem=slug(label);amount=seen.get(stem,0);seen[stem]=amount+1
            anchor=stem if not amount else f"{stem}-{amount}"
            parts=[(i,line)]
        else:
            parts.append((i,line))
    yield from pack(parts,title,anchor)
def focused_excerpt(body,words,budget):
    """Choose whole lines around the most relevant match. Do not slice evidence mid-line."""
    if len(body)<=budget:return body
    lines=[line for line in body.splitlines() if line.strip()]
    options=[]
    for i,line in enumerate(lines):
        if len(line)>budget:continue
        lo=hi=i;total=len(line)
        while lo and total+len(lines[lo-1])+1<=budget:
            lo-=1;total+=len(lines[lo])+1
        while hi+1<len(lines) and total+len(lines[hi+1])+1<=budget:
            hi+=1;total+=len(lines[hi])+1
        seq="\n".join(lines[lo:hi+1]);hits=len(words&set(terms(seq)))
        center=len(words&set(terms(line)))
        options.append(((hits,center,-lo),seq))
    return max(options,default=((0,0,0),""),key=lambda p:p[0])[1]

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
        changed=[p for p in sorted(index) if old.get(p)!=index[p]]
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
            self.con.executemany("INSERT OR REPLACE INTO meta VALUES(?,?)",[("repo",repo),("commit",rev)])
        return len(changed),len(removed)
    def retrieve(self,query,mode="hybrid",limit=6,chars=6000,scope=DEFAULT_SCOPE,kind=None,lang=None,want_rev=None):
        rev=self.meta("commit");repo=self.meta("repo")
        if not rev:raise ValueError("No index. Sync a pinned Git snapshot first.")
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
        def dump(x):return json.dumps(x,ensure_ascii=False,separators=(",",":"))
        for r,how,parent in ordered:
            if len(env["items"])>=limit:break
            used_size=len(dump(env))
            ideal=min(1250,max(140,(chars-160)//min(limit,max(len(ordered),1))-310))
            body=focused_excerpt(r["body"],wordset,ideal)
            if not body:continue
            item=payload(r,how,parent,body)
            if used_size+len(dump(item))+1>chars:
                available=chars-used_size-len(dump(payload(r,how,parent,"")))-8
                if available<65:continue
                body=focused_excerpt(r["body"],wordset,available)
                if not body:continue
                item=payload(r,how,parent,body)
                if used_size+len(dump(item))+1>chars:continue
            env["items"].append(item)
        if not env["items"]:env["status"]="no_match"
        assert len(dump(env))<=chars
        return env
    def decision(self,query,profile,want_rev=None,chars=16000):
        rev=self.meta("commit");repo=self.meta("repo")
        if not rev or (want_rev and want_rev!=rev):raise ValueError("Current pinned index is required.")
        if profile not in PROFILES or not 2400<=chars<=18000 or len(query)>320:
            raise ValueError("Known decision profile, query <=320 chars and budget 2400–18000 required.")
        q=set(terms(query))
        slots=PROFILES[profile]
        out={"commit":rev,"profile":profile,"status":"requires_review","missing":[],
             "guard":"Retrieved sources are not approval. If any requirement is missing, cannot infer the decision. Verify the cited evidence and inspect original and candidate when the decision is visual.",
             "items":[]}
        dump=lambda x:json.dumps(x,ensure_ascii=False,separators=(",",":"))
        available={r[0] for r in self.con.execute("SELECT path FROM docs")}
        for label,path,anchor,keys in slots:
            path,anchor=mirrored_source(path,anchor,available)
            rows=list(self.con.execute("SELECT * FROM chunks WHERE path=? AND (?='' OR anchor=?) ORDER BY first,id",(path,anchor,anchor)))
            if not rows:
                out["missing"].append(label);continue
            # Keep authoritative state anchored at the top, rather than a historical footer.
            if label.startswith(("estado vigente","otras piezas y conjunto","pendientes y foco")):
                r=rows[0]
            else:
                fixed=set(sum((terms(k) for k in keys),[]))
                def strength(x):
                    words=set(terms(x["body"]+" "+x["heading"]))
                    return (len(words&fixed)*4+len(words&q),-x["first"],-x["id"])
                r=max(rows,key=strength)
            url=f"https://github.com/{repo}/blob/{rev}/{quote(path,safe='/')}#L{r['first']}-L{r['last']}"
            text=r["body"] # Mandatory sections are kept intact or flagged missing, never clipped.
            item={"need":label,"path":path,"url":url,"status_reported":r["status"],"text":text}
            if label=="otras piezas y conjunto":
                item["subparts"]=[]
                sections=(("A","a--delantera"),("B","b--empeine"),("C","c--tobillo"),
                          ("D","d--lateral-del-talón"),("uniones compartidas","uniones-compartidas"))
                for part,section in sections:
                    blocks=[b for b in rows if b["anchor"]==section]
                    if not blocks:
                        out["missing"].append(f"{label}: {part}")
                        continue
                    subtext="\n".join(b["body"] for b in blocks)
                    item["subparts"].append({"part":part,"text":subtext,"status_reported":evidence_status(subtext),
                            "url":f"https://github.com/{repo}/blob/{rev}/{quote(path,safe='/')}#L{blocks[0]['first']}-L{blocks[-1]['last']}"})
            if label=="criterio de corrección":
                request=normalized(query)
                ids=["L2d","M3b"] if re.search(r"giro|degradad|brillo|desgas|leather|cuero",request) else []
                if re.search(r"hilo|cosi|costur|thread|seam",request) or not ids:ids.extend(["M2d","L2g"])
                exact=[]
                for rid in ids:
                    hit=next(((rr,l) for rr in rows for l in rr["body"].splitlines() if l.startswith(f"| {rid} |")),None)
                    if hit:
                        rr,l=hit
                        exact.append({"id":rid,"text":l,"url":f"https://github.com/{repo}/blob/{rev}/{quote(path,safe='/')}#L{rr['first']}-L{rr['last']}"})
                    else:out["missing"].append(f"criterio {rid}")
                item["criteria"]=exact
                item["text"]="Use the exact cited rubric rows; weights are source values, not results."
            if profile=="correa-a" and label.startswith("estado vigente"):
                # The latest page records one named comparative JPG.
                m=re.search(r"\]\(([^\s)]+\.(?:jpg|jpeg|png))\)",r["body"],re.I)
                cp=posixpath.normpath(posixpath.join(posixpath.dirname(path),unquote(m[1]))) if m else ""
                if cp.startswith(CASE) and not urlsplit(m[1]).scheme:
                    out["visual"]={"original":ORIGINAL,
                                   "study":f"https://github.com/{repo}/blob/{rev}/{quote(cp,safe='/')}",
                                   "verified_by_index":False}
                else:out["missing"].append("enlace a la prueba visual")
            if len(dump(out))+len(dump(item))+1>chars-100:
                out["missing"].append(label+" (budget)")
                continue
            out["items"].append(item)
        if out["missing"]:out["status"]="missing_context"
        elif profile=="correa-a":out["status"]="requires_visual_review"
        # Assertions are not relied on for clipping; if low budget metadata crowds out slots, signal missing context.
        if len(dump(out))>chars:
            return dict(commit=rev,profile=profile,status="missing_context",missing=["output budget"],items=[],
                        guard="Choose a larger budget or request specific evidence; cannot infer.")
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
    a=p.parse_args()
    db=Database(a.db)
    try:
        if a.action=="sync":
            rev,index,fn=remote(a.remote,a.ref) if a.remote else local(a.clone,a.ref)
            updated,removed=db.sync(a.remote or a.citation_repo,rev,index,fn)
            print(json.dumps({"commit":rev,"documents":db.con.execute("SELECT count(*) FROM docs").fetchone()[0],"updated":updated,"removed":removed}))
        elif a.action=="decision":
            sys.stdout.write(json.dumps(db.decision(a.query,a.profile,a.expect_commit,a.chars),ensure_ascii=False,separators=(",",":")))
        else:
            out=db.retrieve(a.query,a.mode,a.limit,a.chars,a.scope,a.kind,a.lang,a.expect_commit)
            sys.stdout.write(json.dumps(out,ensure_ascii=False,separators=(",",":")))
    except (ValueError,OSError) as exc:p.error(str(exc))
    finally:db.con.close()
if __name__=="__main__":main()
