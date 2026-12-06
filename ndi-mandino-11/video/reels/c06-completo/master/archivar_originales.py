"""Empaqueta solo las fuentes aceptadas en trozos estables de tamaño manejable."""
import csv,hashlib,io,json,sys,zipfile
from pathlib import Path
w=Path(__file__).resolve().parent
arch=w/'originales';arch.mkdir(exist_ok=True)
def digest(b):return hashlib.sha256(b).hexdigest()
def frames():
 for i in range(1,6):
  for _,key,_ in csv.reader((w/f'planos_bloque{i}.tsv').open(),delimiter='\t'):
   yield key
ks=list(frames()); assert len(set(ks))==len(ks)
index=arch/'INDICE.json'
if '--extraer' in sys.argv:
 a=json.loads(index.read_text());seen=set();(w/'frames').mkdir(exist_ok=True)
 for pack in a['lotes']:
  p=arch/pack['archivo'];assert digest(p.read_bytes())==pack['sha256']
  with zipfile.ZipFile(p) as z:
   expected={x['archivo']:x['sha256'] for x in pack['fuentes']}
   assert set(z.namelist())==set(expected) and not seen.intersection(expected)
   for name,h in expected.items():
    assert name==Path(name).name and name.endswith('.png') and name[:-4] in ks
    data=z.read(name);assert digest(data)==h
    f=w/'frames'/name
    if f.exists() and digest(f.read_bytes())==h:continue
    tmp=f.with_suffix('.tmp');tmp.write_bytes(data);tmp.replace(f)
   seen.update(expected)
 assert seen=={f'{k}.png' for k in ks}
else:
 files=[w/'frames'/(k+'.png') for k in ks]
 assert all(p.is_file() for p in files)
 packs=[];cur=[];wgt=0
 for p in files:
  s=p.stat().st_size
  if wgt+s>8_300_000: packs.append(cur);cur=[];wgt=0
  cur.append(p);wgt+=s
 if cur:packs.append(cur)
 info=[]
 for j,paths in enumerate(packs,1):
  p=arch/f'laminas-{j:02}.zip';tmp=p.with_suffix('.tmp')
  sources=[]
  with zipfile.ZipFile(tmp,'w',compression=zipfile.ZIP_STORED) as z:
   for item in paths:
    data=item.read_bytes()
    entry=zipfile.ZipInfo(item.name)
    z.writestr(entry,data)
    sources.append(dict(archivo=item.name,sha256=digest(data)))
  tmp.replace(p);info.append(dict(archivo=p.name,sha256=digest(p.read_bytes()),fuentes=sources))
 tracked={i['archivo'] for i in info}
 for p in arch.glob('laminas-*.zip'):
  if p.name not in tracked:p.unlink()
 index.write_text(json.dumps(dict(lotes=info),indent=2)+'\n')
 print([(p['archivo'],len(p['fuentes']),(arch/p['archivo']).stat().st_size) for p in info])
