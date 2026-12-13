#!/usr/bin/env python3
"""Compare the ordered IDs/weights of the Spanish and English rubrics."""
from collections import Counter
from decimal import Decimal
from pathlib import Path
import re

ROW = re.compile(r'^\| ((?:CE-|T-)?[FLPNMCI][1-5][a-z]) \| (\d+(?:[.,]\d+)?) \|')
FILES = ("RUBRICA_CORRESPONDENCIA_VISUAL.md", "RUBRICA_CORRESPONDENCIA_VISUAL.en.md")

def extract(path):
    rows = [(m[1], Decimal(m[2].replace(",", "."))) for line in path.read_text(encoding="utf-8").splitlines()
            if (m := ROW.match(line))]
    ids = {key for key, _ in rows}
    if not rows or len(ids) != len(rows):
        raise SystemExit(f"{path.name}: no criteria or duplicate IDs / criterios ausentes o repetidos")
    return rows

if __name__ == "__main__":
    root = Path(__file__).parent
    school = root.parent.parent.parent if root.parent.parent.name == "common" else root.parent.parent
    mirror = [school / lang / "skills" / "copiar-por-observacion" / FILES[0] for lang in ("es", "en")]
    paths = mirror if all(p.is_file() for p in mirror) else [root / name for name in FILES]
    left, right = [extract(p) for p in paths]
    if left != right:
        for i in range(max(len(left), len(right))):
            a = left[i] if i < len(left) else None
            b = right[i] if i < len(right) else None
            if a != b:
                raise SystemExit(f"First mismatch / primera diferencia, row {i+1}: ES {a}, EN {b}")
    counts = Counter()
    sums = Counter()
    for key, weight in left:
        group = key.split("-", 1)[0] if "-" in key else "base"
        counts[group] += 1
        sums[group] += weight
    if sums["base"] != Decimal(100):
        raise SystemExit("Base weights do not total 100 / los pesos base no suman 100")
    print("Matched IDs and weights / IDs y pesos coinciden: " + "; ".join(
        f"{group}={counts[group]} checks, {sums[group]:g} points" for group in counts))
