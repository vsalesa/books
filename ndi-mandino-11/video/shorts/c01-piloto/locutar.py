"""Locución de la muestra C01 con Santa y el motivo original.
Ejecutar desde el directorio de producción de audio:
.kok/bin/python ../books-short-c01/locutar.py
"""
from pathlib import Path
import math, json, subprocess, sys
import numpy as np
sys.path.insert(0,str(Path.cwd()))
import producir_h as h
dest=Path(__file__).resolve().parent
SR=h.SR
spec=[
 (0,'El pequeño gran vendedor.',.91,.64),
 (0,'Capítulo uno.',.91,.30),
 (0,'Más allá de la puerta.',.90,1.02),
 (0,'Aún no había salido el sol y ya se oía a los pescadores sacudir las redes contra el muelle.',.90,.43),
 (1,'Elian tenía once años y conocía casi todas las calles de su ciudad.',.89,.52),
 (2,'Lo que deseaba era conocer la primera que no supiera adónde llevaba.',.88,.75),
 (3,'Pero, antes de salir del taller, alguien tenía que confiar en él.',.88,.8),
]
cursor=round(.55*SR); spans=[]; clips=[]
for i,(shot,text,speed,pause) in enumerate(spec):
 x=h.synth(text,speed)
 if i>=3:x=h.contour(x,.12,-.52)
 spans.append([shot,cursor/SR,(cursor+len(x))/SR,text])
 clips.append((cursor,x))
 cursor+=len(x)+round(pause*SR)
duration=math.ceil((cursor/SR+1.6)*24)/24
speech=np.zeros(round(duration*SR),np.float32)
env=np.full(speech.size,.70,np.float32)
for a,x in clips:
 b=a+x.size
 speech[a:b]=x
 af=max(0,a-round(.22*SR)); bf=min(len(env),b+round(.6*SR))
 env[af:a]=np.minimum(env[af:a],np.linspace(.70,.19,a-af))
 env[a:b]=.19
 env[b:bf]=np.minimum(env[b:bf],np.linspace(.19,.70,bf-b))
speech*=.14/max(.001,h.rms(speech[np.abs(speech)>.012]))
music=h.z.score(duration)
mixed=speech[:,None]+music*env[:,None]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-af','acompressor=threshold=-17dB:ratio=1.5:attack=14:release=145:knee=4,loudnorm=I=-17:LRA=7:TP=-1.5','-ar','48000',str(dest/'mezcla-santa.wav')],input=mixed.astype('<f4').tobytes(),check=True)
(dest/'locucion.json').write_text(json.dumps({'voz':'em_santa','musica':'Motivo del viaje (misma partitura de audiolibro)','segundos':duration,'locuciones':[{'plano':shot,'desde':a,'hasta':b,'texto':t} for shot,a,b,t in spans]},ensure_ascii=False,indent=2)+'\n')
print(duration,spans)
