"""Resuelve la pista aprobada sin duplicarla en el repositorio."""
import os,hashlib
from pathlib import Path
C07_AUDIO_HASH='4ca0dd25842403776272ea1b439ef7a007620a0411fb9ec66de13da64a82f006'
def pista(root):
 options=[]
 if os.environ.get('C07_AUDIO'):options.append(Path(os.environ['C07_AUDIO']))
 options.extend([root.parent/'audio-books-v512'/'out-h'/'C07.mp3'])
 options.extend(p/'audiolibro'/'produccion-v2'/'pistas'/'C07.mp3' for p in root.parents)
 for p in options:
  if p.is_file():
   with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
   if actual!=C07_AUDIO_HASH:raise RuntimeError(('Pista distinta de Santa H',p,actual))
   return p.absolute()
 raise FileNotFoundError('C07.mp3: fija C07_AUDIO o completa el checkout del repositorio.')
