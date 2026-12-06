"""Montaje C07. Cada rango parte de la misma pista H, por tiempos de locución."""
import csv,hashlib,json,math,subprocess,sys,os,fcntl
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root=Path(__file__).resolve().parent
nblock=int(sys.argv[1]); timing=json.loads((root/'timing.json').read_text())
pauses=timing['pauses']
bounds=[0,*[p[2] for p in pauses if p[0]=='cambio de escena'],timing['seconds']]
fps=24
preparar='--preparar' in sys.argv
cache=os.environ.setdefault('XDG_CACHE_HOME','/tmp/c07-font-cache')
Path(cache).mkdir(parents=True,exist_ok=True)
round_frame=lambda a:round(a*fps)
begin,end=map(round_frame,bounds[nblock-1:nblock+1])
with (root/f'planos_bloque{nblock}.tsv').open() as f:
 rows=[(round_frame(float(t)),key,action) for t,key,action in csv.reader(f,delimiter='\t')]
assert rows[0][0]==begin and all(a[0]<b[0] for a,b in zip(rows,rows[1:]))
out=root/f'bloque{nblock}';out.mkdir(exist_ok=True)
lock=(out/'.montaje.lock').open('w');fcntl.flock(lock,fcntl.LOCK_EX)
sha=lambda p:hashlib.file_digest(p.open('rb'),'sha256').hexdigest()
claims=[]
pose_map=json.loads((root/'poses.json').read_text())
animator_sha=sha(root/'animar_plano.py')
for (start,key,action),stop in zip(rows,[x[0] for x in rows[1:]]+[end]):
 p=root/'frames'/f'{key}.png'
 if not p.exists():
  if preparar:continue
  raise SystemExit(f'Falta {key}')
 claims.append(dict(key=key,start_frame=start,frames=stop-start,description=action,sha256=sha(p)))
assert (preparar or sum(x['frames'] for x in claims)==end-begin) and len({x['sha256'] for x in claims})==len(claims)
if not preparar:(out/'planos.json').write_text(json.dumps(claims,indent=2,ensure_ascii=False)+'\n')
def cmd(args):subprocess.run(args,check=True)
def ass_time(t):
 c=max(0,round(t*100)); return f'{c//360000}:{c//6000%60:02}:{c//100%60:02}.{c%100:02}'
header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Voz,DejaVu Sans,51,&H00FCF5EA,&H000000FF,&H0027211D,&H8227211D,0,0,0,0,100,100,0,0,1,3.8,1,2,91,91,155,1
Style: Titulo,DejaVu Serif,88,&H00FCF5EA,&H000000FF,&H0027211D,&H8227211D,-1,0,0,0,100,100,0,0,1,4,0,5,81,81,161,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
lo,hi=begin/fps,end/fps
lines=[]
for t,e,s in timing['spans']:
 a,b=max(lo,t),min(hi,e)
 if b<=a: continue
 if nblock==1 and t<8:
  sty='Titulo'; s=s.rstrip('.')
  if t>4: b=12.10
 else:sty='Voz'
 s=s.replace('{','(').replace('}',')')
 lines.append(f'Dialogue: 0,{ass_time(a-lo)},{ass_time(b-lo)},{sty},,0,0,0,,{s}')
(out/'voz.ass').write_text(header+'\n'.join(lines)+'\n')
def render(row):
 key=row['key']
 dest=out/(key+'.mp4')
 token=hashlib.sha256(json.dumps([row['sha256'],row['frames'],pose_map[key],animator_sha],separators=(',',':')).encode()).hexdigest()
 cache_path=dest.with_suffix('.sha256')
 if dest.exists() and cache_path.is_file() and cache_path.read_text()==token:
  count=subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',str(dest)],text=True).strip()
  if count==str(row['frames']):return dest
 tmp=out/(key+'.tmp.mp4')
 cmd([sys.executable,str(root/'animar_plano.py'),str(root/'frames'/f'{key}.png'),str(row['frames']),str(root/'poses.json'),str(tmp)])
 os.replace(tmp,dest)
 cache_path.write_text(token)
 return dest
if '--solo-plan' in sys.argv:raise SystemExit
with ThreadPoolExecutor(max_workers=3) as pool:
 files=list(pool.map(render,claims))
if preparar:raise SystemExit
concat=out/'planos.concat'
concat.write_text(''.join(f"file '{f.name}'\nduration {r['frames']/fps:.10f}\n" for r,f in zip(claims,files)))
from fuente import pista
source=pista(root)
tmp_block=out/f'C07_BLOQUE.{os.getpid()}.tmp.mp4'
cmd(['ffmpeg','-hide_banner','-v','error','-y','-f','concat','-safe','0','-i',str(concat),'-ss',f'{lo:.9f}','-i',str(source),'-t',f'{hi-lo:.9f}','-vf',f"ass={out/'voz.ass'}",'-map','0:v:0','-map','1:a:0','-frames:v',str(end-begin),'-c:v','libx264','-threads','3','-preset','fast','-crf','17','-c:a','aac','-b:a','160k','-movflags','+faststart',str(tmp_block)])
os.replace(tmp_block,out/'C07_BLOQUE.mp4')
