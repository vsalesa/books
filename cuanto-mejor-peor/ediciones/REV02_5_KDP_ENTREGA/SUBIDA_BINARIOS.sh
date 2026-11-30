#!/usr/bin/env bash
# Ejecutar desde un clon local del repositorio con credenciales Git configuradas.
# Uso: bash SUBIDA_BINARIOS.sh /ruta/a/pack_descomprimido
set -euo pipefail
SRC="${1:?Indica carpeta con los PDF y el PNG extraídos del ZIP}"
DEST="cuanto-mejor-peor/ediciones/REV02_5_KDP_ENTREGA"
if [[ ! -d .git ]]; then echo "Ejecuta desde la raíz de vsalesa/books"; exit 1; fi
mkdir -p "$DEST"
for f in CUANTO_MEJOR_PEOR_REV02_5_INTERIOR_A5_KDP_CANDIDATO.pdf CUANTO_MEJOR_PEOR_REV02_5_CUBIERTA_COMPLETA_KDP_CANDIDATO.pdf PORTADA_FRONTAL_ORIGINAL_1772x2512.png; do
  cp "$SRC/$f" "$DEST/$f"
done
(cd "$DEST" && sha256sum -c SHA256SUMS)
git add "$DEST"
git commit -m "artifacts(book): subir binarios de publicación REV02.5"
git push
echo "Binarios publicados y hashes verificados."
