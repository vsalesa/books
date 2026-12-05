"""Resuelve la pista aprobada sin duplicarla en el repositorio."""
import os,hashlib
from pathlib import Path
C02_AUDIO_HASH='b05a59fdb50fde27d3e49fa035621772f57603983bcb5017fc08c0a9a571dd8e'
def pista(root):
 options=[]
 if os.environ.get('C02_AUDIO'):options.append(Path(os.environ['C02_AUDIO']))
 options.extend([root.parent/'audio-books-v512'/'out-h'/'C02.mp3'])
 options.extend(p/'audiolibro'/'produccion-v2'/'pistas'/'C02.mp3' for p in root.parents)
 for p in options:
  if p.is_file():
   with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
   if actual!=C02_AUDIO_HASH:raise RuntimeError(('Pista distinta de Santa H',p,actual))
   return p.absolute()
 raise FileNotFoundError('C02.mp3: fija C02_AUDIO o completa el checkout del repositorio.')
