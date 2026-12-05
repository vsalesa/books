"""Verifica montaje C01 sin reutilización, formato, duración y audio íntegro."""
import hashlib,json,subprocess,sys
from pathlib import Path
out,ref,man=map(Path,sys.argv[1:4])
def ff(args):return subprocess.check_output(args).decode().strip()
rows=json.loads(man.read_text())
assert len(rows)==len({r['sha256_imagen'] for r in rows})==len({r['id'] for r in rows})
assert rows[0]['start']==0 and rows[-1]['end']==23095
assert all(a['end']==b['start'] for a,b in zip(rows,rows[1:]))
q=json.loads(ff(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration','-of','json',str(out)]))['streams']
v,a=q
assert v['width']==1080 and v['height']==1920 and v['nb_frames']=='23095'
assert abs(float(v['duration'])-float(a['duration']))<.07
def audio(p):
 return ff(['ffmpeg','-v','error','-i',str(p),'-map','0:a:0','-c','copy','-f','hash','-'])
assert audio(out)==audio(ref)
r=subprocess.run(['ffmpeg','-v','error','-threads','4','-i',str(out),'-f','null','-'],capture_output=True,check=True)
if r.stderr:raise RuntimeError(r.stderr.decode()[-1500:])
info={'planos':len(rows),'origenes_visuales_unicos':len(set(r['sha256_imagen'] for r in rows)),
      'cuadros_video':23095,'resolucion':[1080,1920],
      'duracion':float(v['duration']),'audio_hash':audio(out),'bytes':out.stat().st_size,
      'sha256':hashlib.file_digest(out.open('rb'),'sha256').hexdigest()}
print(json.dumps(info,ensure_ascii=False,indent=2))
