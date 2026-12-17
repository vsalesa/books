#!/usr/bin/env python3
"""Materializa copias verificadas para ejecutar estudios históricos sin aplanar Git."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import urlopen

CASE = "escuela-agentes/dibujo/common/ejemplos/cuenco"
LEGACY_CASE = "escuela-agentes/dibujo/ejemplos/cuenco"
REPO = "https://raw.githubusercontent.com/vsalesa/books"

def byte_sha(v):
    return hashlib.sha1(f"blob {len(v)}\0".encode()+v).hexdigest()

def safe_rel(rel):
    p=PurePosixPath(rel)
    if p.is_absolute() or any(bit in {".",".."} for bit in p.parts):
        raise ValueError(f"Ruta no válida: {rel}")
    return p.as_posix()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    source=p.add_mutually_exclusive_group(required=True)
    source.add_argument("--clon",type=Path,help="Raíz de un clon del repo")
    source.add_argument("--ref",help="SHA completo de un commit de GitHub")
    p.add_argument("--destino",type=Path,required=True,help="Directorio de trabajo vacío, fuera del repositorio")
    p.add_argument("--grupo",default="pie-correas")
    p.add_argument("--archivo",action="append",default=[],help="Dependencia adicional por su nombre histórico")
    p.add_argument("--sin-original",action="store_true",help="No copiar la referencia oficial")
    a=p.parse_args()
    if a.ref and not re.fullmatch(r"[a-fA-F0-9]{40}",a.ref):
        p.error("--ref debe ser un SHA completo")
    dst=a.destino.resolve()
    case=Path(__file__).resolve().parents[1]
    forbidden=[case,*([a.clon.resolve()] if a.clon else [])]
    if any(dst==f or f in dst.parents for f in forbidden) or (dst.exists() and (not dst.is_dir() or any(dst.iterdir()))):
        p.error("El destino debe ser un directorio vacío y no estar dentro del repositorio")
    def read(rel,ref=None):
        rel=safe_rel(rel)
        if a.clon:
            if not ref:
                return (a.clon/rel).read_bytes()
            # A local repository may already contain the pinned archive.
            local=subprocess.run(['git','-C',str(a.clon),'show',f'{ref}:{rel}'],
                                 capture_output=True,check=False)
            if local.returncode==0:
                return local.stdout
            # A shallow clone can fetch the exact archived object over HTTPS.
        if ref and not re.fullmatch(r"[a-fA-F0-9]{40}",ref):
            raise ValueError(f"Referencia de archivo no válida: {ref}")
        from time import sleep
        for i in range(3):
            try:
                with urlopen(f"{REPO}/{ref or a.ref}/{quote(rel,safe='/')}",timeout=18) as res:
                    return res.read()
            except HTTPError as exc:
                if exc.code==404 or i==2:raise
                sleep(.4*(i+1))
            except OSError:
                if i==2:raise
                sleep(.4*(i+1))
    anchor=CASE
    try:
        routes=json.loads(read(f"{anchor}/herramientas/RUTAS_PRUEBAS.json"))
    except FileNotFoundError:
        anchor=LEGACY_CASE
        routes=json.loads(read(f"{anchor}/herramientas/RUTAS_PRUEBAS.json"))
    except HTTPError as exc:
        if exc.code!=404:raise
        anchor=LEGACY_CASE
        routes=json.loads(read(f"{anchor}/herramientas/RUTAS_PRUEBAS.json"))
    if a.grupo not in routes["groups"]:
        p.error("Grupos: "+", ".join(routes["groups"]))
    names=sorted(set(routes["groups"][a.grupo]+a.archivo))
    if set(names)-routes["files"].keys():
        p.error("Archivos no inventariados: "+", ".join(sorted(set(names)-routes["files"].keys())))
    def fetch(n):
        if PurePosixPath(n).name!=n or n in {".",".."}:raise ValueError(n)
        x=routes["files"][n]; v=read(f"{anchor}/{x['path']}",x.get("archive_ref"))
        if byte_sha(v)!=x["sha"]:raise ValueError(f"Contenido distinto del manifiesto: {n}")
        return n,v
    dst.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(max_workers=12) as pool:
        for n,v in pool.map(fetch,names):
            (dst/n).write_bytes(v)
    if not a.sin_original:
        r=routes["reference"]
        assert r["name"]=="original.png"
        (dst/"original.png").write_bytes(read(r["path"],r["ref"]))
    print(f"{len(names)} dependencias copiadas y verificadas; ejecución en {dst}.")

if __name__=="__main__":
    main()
