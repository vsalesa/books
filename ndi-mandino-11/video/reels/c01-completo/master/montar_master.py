"""C01: un plano por imagen, sin reutilizar originales ni ciclar tomas.
Uso: python montar_sin_repetir.py /ruta/MP4_con_audio_de_Santa
OPCIONES: START=N no necesario; PREFIJO=1 solo prerenderiza tomas disponibles."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv,hashlib,json,math,os,subprocess,sys
D=Path(__file__).resolve().parent
audio=Path(sys.argv[1]).absolute()
os.chdir(D)
prefix=os.environ.get('PREFIJO')=='1'
F=24; TOTAL=23095
rows=[]
if Path('planos.tsv').exists():
 for t,id,mode,nombre in csv.reader(Path('planos.tsv').open(),delimiter='\t'):
  rows.append(dict(start=round(float(t)*F),id=id,mode=mode,nombre=nombre))
else:
 # En el repositorio la hoja JSON es la fuente, y se guardan las láminas originales.
 from PIL import Image
 manifest=json.loads(Path('PLANOS_MASTER.json').read_text())
 for f in sorted(Path('frames/laminas').glob('s*.png')):
  with Image.open(f) as im:
   im=im.convert('RGB');w,h=im.size
   for i,suf in enumerate('abcd'):
    x,y=i%2,i//2
    im.crop((x*w//2+2,y*h//2+2,(x+1)*w//2-2,(y+1)*h//2-2)).save(Path('frames')/(f.stem+suf+'.png'),compress_level=4)
 rows=[{q:r[q] for q in ('start','id','mode','nombre')} for r in manifest]
assert len(rows)==len({r['id'] for r in rows})
for i,r in enumerate(rows):
 r['end']=rows[i+1]['start'] if i<len(rows)-1 else TOTAL
 assert r['end']>r['start']
paths={}; sha={}
for r in rows:
 p0=next((x for x in (Path('frames')/(r['id']+'.png'),Path('frames')/(r['id']+'.jpg')) if x.exists()),None)
 if not p0:
    if prefix:continue
    raise FileNotFoundError(r['id'])
 code=hashlib.sha256(p0.read_bytes()).hexdigest()
 if code in sha:raise ValueError((r['id'],sha[code],'Dibujo repetido'))
 sha[code]=r['id'];r['sha256_imagen']=code;r['dibujo']=p0.as_posix()
 paths[r['id']]=p0
anim={'barco':'barco_A_HD.mp4','redes':'redes_A_HD.mp4','carbon':'carbon_A_HD_v2.mp4','llegada':'llegada_A_HD.mp4','jarra':'jarra_A_HD.mp4'}
out=Path('hd_shots');out.mkdir(exist_ok=True)
def build(r):
 a=r['start'];b=r['end'];n=b-a;k=r['id'];m=r['mode'];shot=out/f'{a:05}-{n:04}-{k}.mp4'
 if shot.exists():return shot
 temp=shot.with_suffix('.tmp.mp4')
 af=f"setsar=1,format=yuv420p,setpts=PTS+{a}/(24*TB),ass=subtitulos.ass,setpts=PTS-STARTPTS"
 cmd=['ffmpeg','-hide_banner','-v','error','-y','-threads','1','-filter_threads','1']
 job=None
 if m in anim:
    p=Path(anim[m])
    if not p.exists(): raise FileNotFoundError(p)
    # No -stream_loop. Una sola actuación y luego, si la narración lo pide,
    # se sostiene el último dibujo en el mismo plano.
    cmd+=['-i',p.as_posix()]
    vf='fps=24,scale=1080:1920:flags=lanczos'
    if m in ('carbon','llegada','jarra'):
       coef={'carbon':1.72,'llegada':1.45,'jarra':1.17}[m]
       vf=f'setpts={coef}*PTS,'+vf
    vf+=f',tpad=stop_mode=clone:stop_duration={n/24:.6f},{af}'
 else:
    job=subprocess.Popen(['python3','movimiento_local.py',str(paths[k]),m,str(n)],stdout=subprocess.PIPE,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})
    cmd+=['-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','24','-i','pipe:0']
    vf='scale=1080:1920:flags=lanczos,'+af
 cmd+=['-an','-vf',vf,'-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-threads','2','-crf','17','-profile:v','high','-g','240','-keyint_min','240','-sc_threshold','0','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',str(temp)]
 rrun=subprocess.run(cmd,stdin=job.stdout if job else None,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
 if job:
    job.stdout.close()
    if job.wait() and rrun.returncode==0:raise RuntimeError('Animación interrumpida '+k)
 if rrun.returncode:raise RuntimeError(rrun.stderr.decode()[-1500:])
 observed=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','default=nw=1:nk=1',str(temp)]))
 if observed!=n:raise RuntimeError((k,n,observed))
 temp.replace(shot)
 print(f'{a/F:6.2f} {b/F:6.2f} {k} {m}',flush=True)
 return shot
selected=[r for r in rows if r['id'] in paths and (os.environ.get('PRIMER_TRAMO')!='1' or r['start']<24*130)]
with ThreadPoolExecutor(max_workers=5) as pool:
 files=list(pool.map(build,selected))
if prefix:sys.exit(0)
assert len(files)==len(rows)
Path('PLANOS_SIN_REPETIR.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
Path('concat_master.txt').write_text(''.join(f"file '{x.as_posix()}'\nduration {(r['end']-r['start'])/24:.9f}\n" for x,r in zip(files,rows)))
output='C01_MASTER_1080P_SANTA_A.mp4'
subprocess.run(['ffmpeg','-hide_banner','-v','error','-y','-f','concat','-safe','0','-i','concat_master.txt','-i',str(audio),
 '-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart',output],check=True)
