"""Resuelve la pista aprobada sin duplicarla en el repositorio."""
import os,hashlib
from pathlib import Path
C03_AUDIO_HASH='c2bad2c96402dc8e7a71b3c9aa8f864756b851d0b9d5414536b1c261ff66b17a'
def pista(root):
 options=[]
 if os.environ.get('C03_AUDIO'):options.append(Path(os.environ['C03_AUDIO']))
 options.extend([root.parent/'audio-books-v512'/'out-h'/'C03.mp3'])
 options.extend(p/'audiolibro'/'produccion-v2'/'pistas'/'C03.mp3' for p in root.parents)
 for p in options:
  if p.is_file():
   with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
   if actual!=C03_AUDIO_HASH:raise RuntimeError(('Pista distinta de Santa H',p,actual))
   return p.absolute()
 raise FileNotFoundError('C03.mp3: fija C03_AUDIO o completa el checkout del repositorio.')
