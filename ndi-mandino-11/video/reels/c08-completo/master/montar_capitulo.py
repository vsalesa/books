"""Une bloques ya verificados y monta la pista H continua una sola vez."""
import json,subprocess
from pathlib import Path
from fuente import pista
root=Path(__file__).resolve().parent
rows=[]; reports=[]
for i in range(1,4):
 block=root/f'bloque{i}'
 r=json.loads((block/'control.json').read_text())
 assert r['decoded_without_errors'] and r['block']==i
 reports.append(r);rows.extend(json.loads((block/'planos.json').read_text()))
n=sum(x['frames'] for x in rows)
assert n==round(json.loads((root/'timing.json').read_text())['seconds']*24)
assert all(a['start_frame']+a['frames']==b['start_frame'] for a,b in zip(rows,rows[1:]))
assert len(rows)==len({r['sha256'] for r in rows})
p=root/'capitulo.concat'
p.write_text(''.join(f"file 'bloque{i}/C08_BLOQUE.mp4'\nduration {r['video_frames']/24:.10f}\n" for i,r in enumerate(reports,1)))
out=root/'C08_MASTER_1080P_SANTA_A.mp4';tmp=out.with_suffix('.tmp.mp4')
subprocess.run(['ffmpeg','-hide_banner','-v','error','-y','-f','concat','-safe','0','-i',str(p),'-i',str(pista(root)),'-t',f'{n/24:.10f}','-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',str(tmp)],check=True)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(tmp)]))
assert len(probe['streams'])==2 and int(probe['streams'][0]['nb_frames'])==n
assert abs(float(probe['format']['duration'])-n/24)<.07
subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(tmp),'-f','null','-'],check=True)
tmp.replace(out)
