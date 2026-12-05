"""Reel C01: renders 24fps with source C01 H-R1 uninterrupted.
Needs timing.json, p01.jpg ... p08.jpg and the corrected audiobook MP3.
Usage: python montar_completo.py /path/to/C01.mp3
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import math, json, os, re, subprocess, sys
from PIL import Image, ImageOps
p=Path(__file__).resolve().parent
os.chdir(p)
audio=Path(sys.argv[1]).absolute()
FPS=24
W,H=720,1280
timing=json.loads(Path('timing.json').read_text())
spans=timing['spans']; sec=timing['seconds']
keys=[]
anchors=[
(1,None),(1,'Aún no había salido el sol'),(4,'Elian tenía once años'),
(3,'Aquella mañana había llegado al taller'),(6,'Otra vez tus caminos'),
(4,'Elian iba a contestarle cuando vio a Daro'),(3,'Cuándo vais a la feria'),
(5,'Diecisiete, dieciocho'),(2,'Esta tiene una grieta'),(5,'Puedo hacerlo mejor'),
(7,'Mara podría hacerlo'),(6,'A la hora de comer'),(6,'No era por el pan'),
(7,'Le mostró la tablilla'),(7,'Elian se quedó un rato más en el patio'),
(2,'En la última encontró una irregularidad'),(7,'Es para no olvidarme de ninguna'),
(8,'A la mañana siguiente'),(8,'En el camino también habrá cosas que no sepamos'),
(4,'Sacó el mapa y lo puso al lado'),
]
pos=-1
for pic,needle in anchors:
 if not needle:keys.append((0.0,pic,'Cabecera'));continue
 ix=next((i for i in range(pos+1,len(spans)) if needle.casefold() in spans[i][2].casefold()),None)
 if ix is not None:
    pos=ix
    val=max(keys[-1][0],spans[ix][0]-.25)
    if val>keys[-1][0]+2:keys.append((val,pic,needle))
 else: print('Motivo sin ancla exacta:',needle,flush=True)
# For long scenes use two framings of the same art, retaining continuity.
refined=[]
for i,(a,pic,n) in enumerate(keys):
 b=keys[i+1][0] if i+1<len(keys) else sec
 q=max(1,math.ceil((b-a)/54))
 for j in range(q):refined.append((a+(b-a)*j/q,pic,n if j==0 else 'detalle de continuidad'))
points=[(round(t*FPS),im,n) for t,im,n in refined]+[(round(sec*FPS),0,'fin')]
Path('planos.json').write_text(json.dumps([[n/FPS,pic,s] for n,pic,s in points],ensure_ascii=False,indent=2)+'\n')
def ass_t(x):
 x=round(x*100);return f'{x//360000}:{(x//6000)%60:02}:{(x//100)%60:02}.{x%100:02}'
def clean(s):return re.sub(r'[{}\\]','',s).lstrip('—')
def event(a,b,t,style):return f'Dialogue: 0,{ass_t(a)},{ass_t(b)},{style},,0,0,0,,{clean(t)}'
head='''[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,DejaVu Sans,34,&H00FCFAF4,&H00FCFAF4,&H900A0805,&H900A0805,0,0,0,0,100,100,0,0,3,7,0,2,68,88,223,1
Style: Titulo,DejaVu Serif,48,&H00FCFAF4,&H00FCFAF4,&H800A0805,&H800A0805,1,0,0,0,100,100,0,0,3,12,0,8,66,66,138,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
caps=[event(.10,10.45,'El pequeño gran vendedor','Titulo'),event(10.60,20.60,'Capítulo 1 · Más allá de la puerta','Titulo')]
last=0
for i,(a,b,s) in enumerate(spans[3:],3):
 stop=max(b-.04,min(b+.20,spans[i+1][0]-.06 if i+1<len(spans) else b+.1))
 caps.append(event(a,stop,s,'Sub'))
Path('subtitulos.ass').write_text(head+'\n'.join(caps)+'\n')
def frame(i):
 start,pic,reason=points[i]; end=points[i+1][0]; n=end-start
 if not n:return None
 f=Path(f' plano-{i:02}.mp4'.strip())
 if f.exists() and f.stat().st_size>10000:return f
 Path('frames').mkdir(exist_ok=True)
 still=Path('frames')/f'p{pic:02}.jpg'; assert still.exists()
 # Ease within each shot; alternation from general frame to detail.
 amp=[.075,.045,.095,.065][i%4]
 base=1.032+(i%3)*.035
 z=(f'{base}+{amp}*(1-cos(PI*on/{max(1,n-1)}))/2') if i%2==0 else (f'{base}+{amp}*(1+cos(PI*on/{max(1,n-1)}))/2')
 xx=['.49+.10*sin(PI*on/N)',' .46+.07*sin(PI*on/N)',' .57-.09*sin(PI*on/N)',' .42+.13*sin(PI*on/N)'][i%4].replace('N',str(n))
 yy=['.45+.08*cos(PI*on/N)','.48-.12*sin(PI*on/N)','.60-.07*cos(PI*on/N)','.43+.11*sin(PI*on/N)'][i%4].replace('N',str(n))
 filt=f"zoompan=z='{z}':x='(iw-iw/zoom)*({xx})':y='(ih-ih/zoom)*({yy})':d={n}:s={W}x{H}:fps={FPS},format=yuv420p"
 tmp=f.with_suffix('.tmp.mp4')
 subprocess.run(['ffmpeg','-hide_banner','-v','error','-y','-threads','1','-filter_threads','1','-i',str(still),'-vf',filt,'-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-threads','1','-crf','27','-maxrate','140k','-bufsize','280k','-g','48',str(tmp)],check=True)
 tmp.replace(f);print(i,round(start/FPS,2),round(end/FPS,2),pic,reason,flush=True)
 return f
if os.environ.get('PRIMEROS_PLANOS')=='1':
 with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(frame,[i for i in range(len(points)-1) if points[i][1]<=4]))
 raise SystemExit(0)
with ThreadPoolExecutor(max_workers=5) as pool:
 segs=list(pool.map(frame,range(len(points)-1)))
Path('concat.txt').write_text('\n'.join(f"file '{s}'" for s in segs if s)+'\n')
def sh(args):subprocess.run(['ffmpeg','-v','error','-y',*args],check=True)
sh(['-f','concat','-safe','0','-i','concat.txt','-c','copy','sin-rotular.mp4'])
sh(['-threads','2','-filter_threads','2','-i','sin-rotular.mp4','-i',str(audio),
    '-vf','ass=subtitulos.ass','-c:v','libx264','-preset','veryfast','-threads','4','-crf','27','-maxrate','145k','-bufsize','290k','-g','48',
    '-map','0:v:0','-map','1:a:0','-c:a','aac','-b:a','72k','-movflags','+faststart',
    '-shortest','C01_REEL_COMPLETO_SANTA.mp4'])
