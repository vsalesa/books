"""Resuelve la pista aprobada sin duplicarla en el repositorio."""
import os,hashlib
from pathlib import Path
C08_AUDIO_HASH='829cf43a875fee1129311770be6099b0b7d4a7d30c88389815d3fa8c723dec2d'
def pista(root):
 options=[]
 if os.environ.get('C08_AUDIO'):options.append(Path(os.environ['C08_AUDIO']))
 options.extend([root.parent/'audio-books-v512'/'out-h'/'C08.mp3'])
 options.extend(p/'audiolibro'/'produccion-v2'/'pistas'/'C08.mp3' for p in root.parents)
 for p in options:
  if p.is_file():
   with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
   if actual!=C08_AUDIO_HASH:raise RuntimeError(('Pista distinta de Santa H',p,actual))
   return p.absolute()
 raise FileNotFoundError('C08.mp3: fija C08_AUDIO o completa el checkout del repositorio.')
