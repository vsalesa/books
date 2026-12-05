"""C01 completo: máster de primera pasada, A, subtítulos del audiolibro.
Ejecutar: python montar_master.py /ruta/C01_REEL_COMPLETO_SANTA.mp4
Las poses escénicas se renderizan primero: 'barco_A_HD.mp4', 'redes_A_HD.mp4',
'carbon_A_HD_v2.mp4', 'jarra_A_HD.mp4'. Los MP4 pequeños se conservan aparte."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,os,subprocess,sys
root=Path(__file__).resolve().parent
audio=Path(sys.argv[1]).absolute()
os.chdir(root)
# Puntos de corte referidos a la H revisada.
story=[
 (0,'p01',0),(3.20,'barco_A_HD',0),(15.20,'p01',0),
 (20.73,'redes_A_HD',0),(32.73,'redes',0),(41.20,'p01',1),
 (58.71,'p04',0),(73.92,'carbon_A_HD_v2',0),(79.42,'carbon',0),
 (94.24,'mara-cesta',0),(113.43,'carbon',1),(130.09,'llegada_A_HD',0),
 (148.48,'daro',1),(174.00,'p04',1),(195.69,'p03',0),
 (222.30,'p05',0),(237.44,'recuento',0),(270.05,'p03',1),
 (296.07,'recuento',1),(321.80,'cliente',0),(334.666667,'jarra_A_HD',0),
 (340.166667,'cliente',1),(358.97,'p05',1),(379.36,'salma-encargo',0),
 (412.64,'p03',0),(443.00,'salma-encargo',1),(475.55,'pan-migas',1),
 (505.62,'p04',0),(542.90,'p06',0),(572.21,'p06',1),
 (592.32,'pan-migas',0),(611.04,'p06',0),(636.60,'mara-cesta',1),
 (662.52,'pan-migas',1),(666.11,'marcas',0),(691.40,'p06',0),
 (713.43,'marcas',1),(729.65,'carbon',1),(750.00,'p07',0),
 (768.67,'probar',0),(786.44,'probar',1),(802.79,'marcas',0),
 (827.72,'p07',1),(841.66,'salma-condicion',0),(879.70,'mapa-final',1),
 (903.56,'p08',0),(921.20,'salma-condicion',1),(946.23,'mapa-final',0),
]
FALLBACK={'mara-cesta':'p06','cliente':'p05','recuento':'p05','pan-migas':'p06','marcas':'p07'}
part=Path('hd_shots');part.mkdir(exist_ok=True)
plan=[]
for t,id,crop in story:
 media=next((x for x in [Path(id+'.mp4'),Path('frames')/(id+'.png'),Path('frames')/(id+'.jpg')] if x.exists()),None)
 if media is None and id in FALLBACK:
    media=Path('frames')/(FALLBACK[id]+'.jpg')
 if media is None or not media.exists():raise FileNotFoundError(id)
 plan.append((round(t*24),id,crop,media))
total_frames=23095
Path('PLANOS_MASTER.json').write_text(json.dumps([{'desde':round(n/24,4),'recurso':m.as_posix(),'nombre':key,'detalle':bool(crop)} for n,key,crop,m in plan],ensure_ascii=False,indent=2)+'\n')
def make(i):
 a,key,crop,m=plan[i];b=plan[i+1][0] if i+1<len(plan) else total_frames
 n=b-a
 out=part/f'{i:03}-{m.stem}.mp4'
 if out.exists():return out
 cmd=['ffmpeg','-hide_banner','-v','error','-y','-threads','1','-filter_threads','1']
 if m.suffix=='.mp4':
    cmd+=(['-i',str(m)] if key=='llegada_A_HD' else ['-stream_loop','-1','-i',str(m)])
    vf='fps=24,scale=1080:1920:flags=lanczos'
    if key=='llegada_A_HD':vf+=',tpad=stop_mode=clone:stop_duration=23'
 else:
    cmd+=['-loop','1','-framerate','24','-i',str(m)]
    if crop:
       vf="crop=trunc(iw*.87/2)*2:trunc(ih*.87/2)*2:(iw-ow)/2:(ih-oh)*.43,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"
    else:
       vf="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"
 vf+=f",setsar=1,format=yuv420p,setpts=PTS+{a}/(24*TB),ass=subtitulos.ass,setpts=PTS-STARTPTS"
 tmp=out.with_suffix('.tmp.mp4')
 cmd+=['-an','-vf',vf,'-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-threads','2','-crf','16','-profile:v','high','-g','120','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709',str(tmp)]
 r=subprocess.run(cmd,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
 if r.returncode:raise RuntimeError(r.stderr.decode()[-1500:])
 tmp.replace(out)
 print(f'{i+1}/{len(plan)}: {key} {a/24:.2f}–{b/24:.2f}',flush=True)
 return out
with ThreadPoolExecutor(max_workers=5) as pool:
    outputs=list(pool.map(make,range(len(plan))))
ends=[n for n,_,_,_ in plan[1:]]+[total_frames]
Path('concat_master.txt').write_text(''.join(f"file '{x.as_posix()}'\nduration {(end-start)/24:.9f}\n" for x,end,(start,*_) in zip(outputs,ends,plan)))
subprocess.run(['ffmpeg','-hide_banner','-v','error','-y','-f','concat','-safe','0','-i','concat_master.txt','-i',str(audio),
 '-map','0:v:0','-map','1:a:0','-c','copy','-movflags','+faststart','C01_MASTER_1080P_SANTA_A.mp4'],check=True)
