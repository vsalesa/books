#!/usr/bin/env python3
"""Gate for full-scene review; prevents silently dropping visible regions."""
import argparse
import json
from pathlib import Path

FIELDS=("crop","material","light","evidence","verdict","next")
VERDICTS={"pasa","iterar","preservar","fuera_de_alcance"}
def audit(s):
    missing=[]
    regions=s.get("visible_regions",[])
    rows=s.get("reviews",{})
    if not regions or len(set(regions))!=len(regions):missing.append("Falta un inventario único de zonas visibles.")
    for name in regions:
        if name not in rows:
            missing.append(f"{name}: sin revisión")
            continue
        r=rows[name]
        for field in FIELDS:
            if not isinstance(r.get(field),str) or not r[field].strip():missing.append(f"{name}: falta {field}")
        if r.get("verdict") not in VERDICTS:missing.append(f"{name}: veredicto no válido")
    for name in rows.keys()-set(regions):missing.append(f"{name}: revisión sin zona inventariada")
    if not isinstance(s.get("whole_view"),str) or not s["whole_view"].strip():missing.append("Falta revisión del conjunto.")
    return missing
def filled(v):
    return isinstance(v,str) and bool(v.strip())

CHECK_FIELDS=("detection","reference","criterion","before_after","output_check")
CHECK_ORIGINS={"autonomo","usuario","fuente_externa"}
CHECK_DECISIONS={"corregido","preservado","pendiente","pendiente_critico"}

def audit_autonomous(s):
    missing=[]
    if not filled(s.get("inspection_before_feedback")):
        missing.append("Falta la revisión inicial fijada antes de recibir pistas.")
    for name in s["visible_regions"]:
        row=s["reviews"][name]
        if row["verdict"]=="fuera_de_alcance":
            continue
        if row["verdict"]=="iterar":
            missing.append(f"{name}: sigue en iteración")
        checks=row.get("checks")
        if not isinstance(checks,dict) or not checks:
            missing.append(f"{name}: falta evidencia por rasgo")
            continue
        for feat,check in checks.items():
            label=f"{name} / {feat}"
            if not filled(feat) or not isinstance(check,dict):
                missing.append(f"{label}: rasgo no válido")
                continue
            for field in CHECK_FIELDS:
                if not filled(check.get(field)):
                    missing.append(f"{label}: falta {field}")
            origin=check.get("origin")
            if not isinstance(origin,str) or origin not in CHECK_ORIGINS:
                missing.append(f"{label}: procedencia no válida")
            elif origin!="autonomo":
                missing.append(f"{label}: detección asistida ({origin})")
            decision=check.get("decision")
            if not isinstance(decision,str) or decision not in CHECK_DECISIONS:
                missing.append(f"{label}: decisión no válida")
            elif decision in {"pendiente","pendiente_critico"}:
                missing.append(f"{label}: con evidencia pendiente ({decision})")
    if all(s["reviews"][name]["verdict"]=="fuera_de_alcance" for name in s["visible_regions"]):
        missing.append("Ninguna zona relevante evaluada.")
    return missing

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("review",type=Path);p.add_argument("--autonomo",action="store_true",help="Exige evidencias por rasgo y marca las detecciones asistidas.");a=p.parse_args()
    s=json.loads(a.review.read_text())
    bad=audit(s)
    if a.autonomo and not bad:bad=audit_autonomous(s)
    if bad:print("\n".join(bad));raise SystemExit(1)
    pending=[n for n in s["visible_regions"] if s["reviews"][n]["verdict"]=="iterar"]
    print(f"Cobertura documentada: {len(s['visible_regions'])} zonas. No equivale a aprobación visual.")
    print("Pendientes: "+(", ".join(pending) if pending else "ninguna marcada"))
    if a.autonomo:print("Revisión autónoma: estructura de la evidencia válida; no verifica por sí sola el contenido visual ni la procedencia.")
