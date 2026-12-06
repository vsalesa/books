"""Verifica duración, descodificación, pistas y huella única de todas las fuentes."""
from pathlib import Path
import json,subprocess,sys,hashlib,collections
import numpy as np
from scipy.signal import correlate
root=Path(__file__).resolve().parent
k=int(sys.argv[1]); target=root/f'bloque{k}'; video=target/'C03_BLOQUE.mp4'
rows=json.loads((target/'planos.json').read_text())
assert len(set(r['sha256'] for r in rows))==len(rows)
for r in rows:
 p=root/'frames'/f'{r["key"]}.png'
 with p.open('rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
assert all(a['start_frame']+a['frames']==b['start_frame'] for a,b in zip(rows,rows[1:]))
a=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(video)]))
v=next(s for s in a['streams'] if s['codec_type']=='video'); u=next(s for s in a['streams'] if s['codec_type']=='audio')
n=sum(r['frames'] for r in rows)
assert int(v['nb_frames'])==n and (v['width'],v['height'],v['r_frame_rate'])==(1080,1920,'24/1')
assert abs(float(a['format']['duration'])-n/24)<.07
assert abs(float(u['duration'])-n/24)<.07
subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(video),'-f','null','-'],check=True)
from fuente import pista
audio=pista(root)
def pcm(p,t):
 return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(p),'-t','2.3','-vn','-ar','8000','-ac','1','-f','f32le','-']),'<f4').astype(np.float64)
delays=[];coefficients=[]
for loc in [4.5,n/72+.57,n/48+1.6,n/24-4.1]:
 if loc<0: continue
 test=pcm(video,loc)
 expected=pcm(audio,loc+rows[0]['start_frame']/24)
 x=test[2000:15600]
 y=expected
 c=correlate(y,x,mode='valid')
 dt=c.argmax()
 corr=float(np.corrcoef(x,y[dt:dt+len(x)])[0,1])
 lag=round((dt-2000)/8,3)
 if np.linalg.norm(x)>1e-4:
  assert abs(lag)<60 and corr>.91,(loc,lag,corr)
  delays.append(lag);coefficients.append(round(corr,5))
report=dict(block=k,shots=len(rows),unique_sources=len(rows),video_frames=n,width=1080,height=1920,fps=24,seconds=n/24,audio_s=float(u['duration']),audio_lag_ms=delays,audio_match=coefficients,first_frame=rows[0]['start_frame'],last_frame_exclusive=rows[-1]['start_frame']+rows[-1]['frames'],decoded_without_errors=True)
(target/'control.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(report)
