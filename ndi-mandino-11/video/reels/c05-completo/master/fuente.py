"""Resuelve la pista aprobada sin duplicarla en el repositorio."""
import os,hashlib
from pathlib import Path
C05_AUDIO_HASH='bec4390cb62bd87f26bc929c016c43712ffa3e3efe34b83c2746645cf76e6529'
def pista(root):
 options=[]
 if os.environ.get('C05_AUDIO'):options.append(Path(os.environ['C05_AUDIO']))
 options.extend([root.parent/'audio-books-v512'/'out-h'/'C05.mp3'])
 options.extend(p/'audiolibro'/'produccion-v2'/'pistas'/'C05.mp3' for p in root.parents)
 for p in options:
  if p.is_file():
   with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
   if actual!=C05_AUDIO_HASH:raise RuntimeError(('Pista distinta de Santa H',p,actual))
   return p.absolute()
 raise FileNotFoundError('C05.mp3: fija C05_AUDIO o completa el checkout del repositorio.')
