"""Informe reproducible del capítulo exportado."""
from pathlib import Path
import hashlib,json,subprocess
import numpy as np
from scipy.signal import correlate
from fuente import pista
w=Path(__file__).resolve().parent
v=w/'C08_MASTER_1080P_SANTA_A.mp4'
reports=[json.loads((w/f'bloque{k}'/'control.json').read_text()) for k in range(1,4)]
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(v)]))
video,audio=probe['streams'];n=sum(r['video_frames'] for r in reports)
assert int(video['nb_frames'])==n==11509 and (video['width'],video['height'],video['r_frame_rate'])==(1080,1920,'24/1')
assert abs(float(audio['duration'])-n/24)<.07
p=pista(w)
def sha(f):
 with f.open('rb') as s:return hashlib.file_digest(s,'sha256').hexdigest()
def pcm(f,t):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(f),'-t','2.3','-vn','-ar','8000','-ac','1','-f','f32le','-']),'<f4').astype(np.float64)
anchors=[21.5,53.0,98.8,153.3,172.0,229.9,276.8,321.3,374.4,435.4,474.3]
checks=[]
for t in anchors:
 x=pcm(v,t)[2000:15600];y=pcm(p,t)
 assert np.linalg.norm(x)>1e-4,t
 i=int(correlate(y,x,mode='valid').argmax())
 c=float(np.corrcoef(x,y[i:i+len(x)])[0,1]); l=round((i-2000)/8,3)
 assert abs(l)<60 and c>.91,(t,l,c)
 checks.append(dict(segundo=t,desfase_ms=l,correlacion_pcm=round(c,5)))
rows=[r for k in range(1,4) for r in json.loads((w/f'bloque{k}'/'planos.json').read_text())]
assert len(rows)==len(set(r['sha256'] for r in rows))==53
assert rows[0]['start_frame']==0 and rows[-1]['start_frame']+rows[-1]['frames']==n
assert all(a['start_frame']+a['frames']==b['start_frame'] for a,b in zip(rows,rows[1:]))
(w/'PLANOS_MASTER.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
out=dict(capitulo='La demostración del siglo',fuente_audio_sha256=sha(p),master_sha256=sha(v),bytes=v.stat().st_size,
         fotogramas=n,duracion_video=n/24,ancho=video['width'],alto=video['height'],fps=24,
         planos=len(rows),originales=len(rows),bloques=reports,cotejo_audio_continuo=checks)
(w/'CONTROL_MASTER.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print({k:v for k,v in out.items() if k not in ('bloques','cotejo_audio_continuo')})
