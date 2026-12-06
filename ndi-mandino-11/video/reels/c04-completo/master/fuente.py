"""Resuelve la pista aprobada sin duplicarla en el repositorio."""
import os,hashlib
from pathlib import Path
C04_AUDIO_HASH='d196087b54de56dabbd2de1fed36df490771b15affaa1f17e782668a861557e9'
def pista(root):
 options=[]
 if os.environ.get('C04_AUDIO'):options.append(Path(os.environ['C04_AUDIO']))
 options.extend([root.parent/'audio-books-v512'/'out-h'/'C04.mp3'])
 options.extend(p/'audiolibro'/'produccion-v2'/'pistas'/'C04.mp3' for p in root.parents)
 for p in options:
  if p.is_file():
   with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
   if actual!=C04_AUDIO_HASH:raise RuntimeError(('Pista distinta de Santa H',p,actual))
   return p.absolute()
 raise FileNotFoundError('C04.mp3: fija C04_AUDIO o completa el checkout del repositorio.')
