#!/usr/bin/env python3
"""Genera el SVG a partir de las filas del tablero, sin puntuaciones duplicadas."""
import argparse
import hashlib
import re
from collections import Counter
from pathlib import Path
from html import escape

ROW=re.compile(r'^\|\s*([A-Z][A-Za-z0-9]+)\s*\|\s*(.*?)\s*\|\s*([0-4]/4|—)\s*\|')
BG={"0":"#833935","1":"#a54b47","2":"#dfac62","3":"#3f7b76","4":"#28573e","—":"#77747f"}
def parse(src):
    groups=[];ids=set();scores=Counter()
    for line in src.splitlines():
        if line.startswith("## "):groups.append((line[3:].strip(),[]))
        m=ROW.match(line)
        if not m:continue
        if not groups:raise ValueError("Fila sin encabezado")
        name,_,level=m.groups();level=level[0]
        if name in ids:raise ValueError(f"ID repetido: {name}")
        ids.add(name);groups[-1][1].append((name,level));scores[level]+=1
    groups=[g for g in groups if g[1]]
    if not groups:raise ValueError("No hay detalles legibles en el tablero")
    stated=re.search(r'\*\*(\d+) detalles registrados',src)
    if stated and int(stated[1])!=len(ids):raise ValueError("El total escrito no coincide con las filas")
    for n in range(5):
        row=re.search(rf'^\| {n}/4 \| .*? \| (\d+) \|$',src,re.M)
        if row and int(row[1])!=scores[str(n)]:raise ValueError(f"El total de {n}/4 no coincide con las filas")
    return groups,scores

def draw_checklist(src,lang="es"):
    groups,scores=parse(src)
    counts=sum(scores.values())
    found={}
    for line in src.splitlines():
        if not (m:=ROW.match(line)):
            continue
        columns=[v.strip() for v in line.strip("|").split("|")]
        if len(columns)<6 or not columns[3] or not columns[4] or not columns[5]:
            raise ValueError(f"{m[1]}: falta estado, prueba siguiente o evidencia")
        feature,summary,grade,stage,next_step,evidence=columns[:6]
        complete=grade=="4/4"
        if complete and (not re.match(r"^\[?(?:validado|verificado|aprobado|aceptado|validated|verified|approved|accepted)\b",stage,re.I)
                         or not re.search(r"\[[^\]]+\]\([^\s)]+\)",evidence)):
            raise ValueError(f"{feature}: 4/4 exige estado verificado y evidencia enlazada")
        found[feature]=(summary,grade,stage,next_step,evidence,complete)
    if len(found)!=counts:
        raise ValueError("El checklist no cubre todos los detalles")
    all_done=scores["4"]==counts
    latest=re.search(r'^\*\*(?:Último cotejo para el SVG|Latest comparison for the SVG):\*\* (.+)$',src,re.M)
    lines=["# Lista de comprobación · cuenco","",
           f"**Estado total: {'COMPLETO' if all_done else 'ABIERTO'} · {scores['4']}/{counts} comprobaciones completas.**","",
           "Una casilla se marca solo con 4/4, un estado verificado y evidencia. Un ensayo, una selección provisional, un 3/4 o una nota ausente no cierran una comprobación.",
           "Esta lista se genera desde el [tablero](TABLERO_DE_PROGRESO.md#última-evolución-del-dibujo), no se edita por separado.",""]
    if lang=="en":
        lines=["# Review checklist · bowl","",
               f"**Overall status: {'COMPLETE' if all_done else 'OPEN'} · {scores['4']}/{counts} checks complete.**","",
               "Tick a box only when it scores 4/4, has verified status and has evidence. A trial, provisional selection, 3/4 or missing score does not close a check.",
               "This list is generated from the [progress board](TABLERO_DE_PROGRESO.md#latest-development-of-the-drawing); do not edit it separately.",""]
    if latest:
        label="Latest review" if lang=="en" else "Última revisión"
        lines.extend([f"**{label}:** {latest[1]}",""])
    for group,rows in groups:
        lines.extend(["## "+group,""])
        for feature,level in rows:
            summary,grade,stage,next_step,evidence,complete=found[feature]
            row=f"- [{'x' if complete else ' '}] **{feature} · {summary}**. "
            if lang=="en":
                row+=f"Status: {'Complete' if complete else 'Open'} ({grade}; {stage}). Check: {next_step} Evidence: {evidence}"
            else:
                row+=f"Estado: {'Completo' if complete else 'Abierto'} ({grade}; {stage}). Comprobación: {next_step} Evidencia: {evidence}"
            lines.append(row)
        lines.append("")
    return "\n".join(lines)+"\n"


def draw(src):
    groups,scores=parse(src)
    total=sum(scores.values());good=scores["3"]+scores["4"]
    w=1480;ins=50;h=466+len(groups)*91
    ink="#272627";muted="#565355"
    items=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="name description">',
           "<title id=\"name\">Correspondencia con el original · estudio del cuenco</title>",
           f'<desc id="description">{total} detalles, {good} suficientes, {scores["4"]} con 4 de 4.</desc>',
           f'<!-- tablero sha256: {hashlib.sha256(src.encode()).hexdigest()} -->']
    def rect(x,y,width,height,fill,r=0):
        items.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{r}" fill="{fill}"/>')
    def text(x,y,value,size,fill=ink,weight=400):
        items.append(f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}">{escape(str(value))}</text>')
    def tt(k):return "#2d2119" if k=="2" else "#fffaf4"
    rect(0,0,w,h,"#f9f5ef")
    items.append('<g font-family="system-ui, DejaVu Sans, sans-serif">')
    text(ins,55,"ESTUDIO DEL CUENCO   /   TABLERO DE CALIDAD",21,"#755943",700)
    text(ins,126,"Correspondencia con el original",52,ink,700)
    text(ins,176,f"{total} detalles · {good} con correspondencia suficiente · Total {'completo' if scores['4']==total else 'abierto'}: {scores['4']}/{total}",26,muted)
    categories=[("0","No se distingue"),("1","Lejos"),("2","Parcial"),("3","Suficiente"),("4","Meta"),("—","Sin nota")]
    for j,(k,label) in enumerate(categories):
        x=ins+j*229
        rect(x,212,205,90,BG[k],12)
        text(x+15,247,f"{k if k=='—' else k+'/4'}   ·   {scores[k]}",24,tt(k),700)
        text(x+15,285,label,17,tt(k))
    text(ins,349,"DESPIECE POR ZONA",21,ink,700)
    text(468,349,"Cada ficha muestra ID y nota; el tablero conserva criterio y evidencia.",19,muted)
    for i,(group,rows) in enumerate(groups):
        y=371+i*91
        rect(ins,y,w-ins*2,72,"#efe7da" if i%2==0 else "#f2ebe2",10)
        text(ins+15,y+45,group,22,ink,700)
        x0=468;gap=10;bw=min(85,(w-ins-14-x0-(len(rows)-1)*gap)//len(rows))
        if bw<45:raise ValueError("Demasiadas fichas en un grupo; dividirlo")
        for j,(name,level) in enumerate(rows):
            x=x0+j*(bw+gap)
            items.append(f'<g data-detail="{escape(name,quote=True)}">')
            rect(x,y+8,bw,55,BG[level],8)
            text(x+8,y+30,name,15,tt(level),700)
            text(x+8,y+53,level if level=="—" else level+"/4",16,tt(level))
            items.append("</g>")
    text(ins,404+len(groups)*91,"Meta: 4/4 por detalle aplicable. Ensayado no significa aprobado. Sin promedios que oculten pendientes.",19,muted)
    latest=re.search(r'^\*\*Último cotejo para el SVG:\*\* (.+)$',src,re.M)
    if latest:
        text(ins,438+len(groups)*91,latest[1],19,muted)
    items.extend(["</g>","</svg>"])
    return "\n".join(items)+"\n"

if __name__=="__main__":
    root=Path(__file__).resolve().parent
    if root.name=="herramientas":root=root.parent
    school=root.parent.parent.parent if root.parent.parent.name=="common" else root.parent.parent
    spanish=school/"es"/"ejemplos"/"cuenco"/"TABLERO_DE_PROGRESO.md"
    english=school/"en"/"ejemplos"/"cuenco"/"TABLERO_DE_PROGRESO.md"
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tablero",type=Path,help="Tablero ES; si no se indica, usa el árbol español si existe")
    p.add_argument("--tablero-en",type=Path,help="English board in a separate path")
    p.add_argument("--out",type=Path,default=root/"ESTADO_PROGRESO_CUENCO.svg")
    p.add_argument("--checklist",type=Path,help="Ruta de la lista ES")
    p.add_argument("--checklist-en",type=Path,help="English checklist path")
    a=p.parse_args()
    file_es=a.tablero or (spanish if spanish.is_file() else root/"TABLERO_DE_PROGRESO.md")
    file_en=a.tablero_en or (english if a.tablero is None and spanish.is_file() else None)
    if a.checklist_en and not file_en:
        p.error("--checklist-en requires an English board")
    source=file_es.read_text(encoding="utf-8")
    vector,checklist=draw(source),draw_checklist(source)
    if file_en:
        translated=file_en.read_text(encoding="utf-8")
        groups_es,_=parse(source)
        groups_en,_=parse(translated)
        if [item for _,rows in groups_es for item in rows]!=[item for _,rows in groups_en for item in rows]:
            raise ValueError("Los tableros ES y EN no tienen los mismos detalles y notas")
        checklist_en=draw_checklist(translated,"en")
    check_es=a.checklist or (file_es.with_name("CHECKLIST_REVISION.md") if file_es==spanish else a.out.with_name("CHECKLIST_REVISION.md"))
    a.out.write_text(vector,encoding="utf-8")
    check_es.write_text(checklist,encoding="utf-8")
    if file_en:
        (a.checklist_en or file_en.with_name("CHECKLIST_REVISION.md")).write_text(checklist_en,encoding="utf-8")
    print(dict(parse(source)[1]))
