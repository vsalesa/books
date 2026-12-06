"""Comprueba el mapa narrativo completo y cada original ya disponible."""
import csv,hashlib,json
from pathlib import Path
from PIL import Image,ImageOps
from collections import Counter
import numpy as np
p=Path(__file__).resolve().parent
t=json.loads((p/'timing.json').read_text())
b=[0,*[a[2] for a in t['pauses'] if a[0]=='cambio de escena'],t['seconds']]
fps=24
ids=set(); sha_keys={}; fingerprints={}; report=[]
for i in range(1,4):
 a=list(csv.reader((p/f'planos_bloque{i}.tsv').open(),delimiter='\t'))
 assert all(len(x)==3 and x[2].strip() for x in a)
 keys=[k for _,k,_ in a]; assert len(set(keys))==len(keys) and ids.isdisjoint(keys);ids.update(keys)
 frames=[round(float(row[0])*fps) for row in a]+[round(b[i]*fps)]
 assert frames[0]==round(b[i-1]*fps) and all(0<y-x<=24*19 for x,y in zip(frames,frames[1:]))
 ready=[]
 for k in keys:
  f=p/'frames'/f'{k}.png'
  if not f.exists():continue
  with f.open('rb') as s:sha=hashlib.file_digest(s,'sha256').hexdigest()
  assert sha not in sha_keys,(k,sha_keys.get(sha));sha_keys[sha]=k
  img=Image.open(f).convert('L'); pic=np.asarray(img.resize((17,16),Image.Resampling.LANCZOS))
  fingerprints[k]=pic[:,1:]>pic[:,:-1]
  assert img.height>400 and img.width>220
  ready.append(k)
 report.append(dict(bloque=i,segundos=(frames[-1]-frames[0])/24,planos=len(a),originales_preparados=len(ready),faltan=[k for k in keys if k not in ready]))
def shas(data):
 if isinstance(data,dict):
  for v in data.values():yield from shas(v)
 elif isinstance(data,list):
  for v in data:yield from shas(v)
 elif isinstance(data,str) and len(data)==64 and all(c in '0123456789abcdef' for c in data):yield data
refs=(p.parent/'books-apertura-v2'/'PLANOS_SIN_REPETIR.json',
 p.parent/'books-video-c02'/'PLANOS_MASTER.json',
 p.parent/'books-video-c03'/'PLANOS_MASTER.json',
 p.parent/'books-video-c04'/'PLANOS_MASTER.json',
 p.parent/'books-video-c04'/'PLANOS_MASTER.json',
 p.parent/'books-video-c05'/'PLANOS_MASTER.json',
 p.parents[1]/'c05-completo'/'master'/'PLANOS_MASTER.json',
 p.parent/'books-video-c06'/'PLANOS_MASTER.json',
 p.parents[1]/'c06-completo'/'master'/'PLANOS_MASTER.json',
 p.parent/'books-video-c07'/'PLANOS_MASTER.json',
 p.parents[1]/'c07-completo'/'master'/'PLANOS_MASTER.json',
 p.parents[1]/'c01-completo'/'master'/'PLANOS_MASTER.json',
 p.parents[1]/'c02-completo'/'master'/'PLANOS_MASTER.json',
 p.parents[1]/'c03-completo'/'master'/'PLANOS_MASTER.json',
 p.parents[1]/'c04-completo'/'master'/'PLANOS_MASTER.json')
for ref in refs:
 if ref.is_file(): assert set(shas(json.loads(ref.read_text()))).isdisjoint(sha_keys)
similar=[(x,y,int(np.count_nonzero(a^bb))) for x,a in fingerprints.items() for y,bb in fingerprints.items() if x<y and np.count_nonzero(a^bb)<37]
print(json.dumps(dict(planos_total=len(ids),originales_total=len(fingerprints),bloques=report,similitud_revisar=similar),ensure_ascii=False,indent=2))
