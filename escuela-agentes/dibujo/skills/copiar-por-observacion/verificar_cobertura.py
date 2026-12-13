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
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("review",type=Path);a=p.parse_args()
    s=json.loads(a.review.read_text())
    bad=audit(s)
    if bad:print("\n".join(bad));raise SystemExit(1)
    pending=[n for n in s["visible_regions"] if s["reviews"][n]["verdict"]=="iterar"]
    print(f"Cobertura documentada: {len(s['visible_regions'])} zonas. No equivale a aprobación visual.")
    print("Pendientes: "+(", ".join(pending) if pending else "ninguna marcada"))
