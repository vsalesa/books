"""Resuelve la pista aprobada sin duplicarla en el repositorio."""
import os,hashlib
from pathlib import Path
C06_AUDIO_HASH='e3b67b9ae9c32a202dcb0eab9e84dd7fff28d895c2d29287127cd1312d55016c'
def pista(root):
 options=[]
 if os.environ.get('C06_AUDIO'):options.append(Path(os.environ['C06_AUDIO']))
 options.extend([root.parent/'audio-books-v512'/'out-h'/'C06.mp3'])
 options.extend(p/'audiolibro'/'produccion-v2'/'pistas'/'C06.mp3' for p in root.parents)
 for p in options:
  if p.is_file():
   with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
   if actual!=C06_AUDIO_HASH:raise RuntimeError(('Pista distinta de Santa H',p,actual))
   return p.absolute()
 raise FileNotFoundError('C06.mp3: fija C06_AUDIO o completa el checkout del repositorio.')
