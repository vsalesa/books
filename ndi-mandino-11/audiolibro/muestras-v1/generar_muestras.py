#!/usr/bin/env python3
"""Genera tres muestras equivalentes. Ejecutar dentro de directorio del audiolibro."""
from pathlib import Path
import math, re, subprocess, wave, json, hashlib
import numpy as np
import onnxruntime as ort
from kokoro_onnx import Kokoro
opt=ort.SessionOptions();opt.intra_op_num_threads=3;opt.inter_op_num_threads=1
session=ort.InferenceSession("model/kokoro-v1.0.onnx",opt,providers=["CPUExecutionProvider"])
syn=Kokoro.from_session(session,"model/voices-v1.0.bin")
s=Path("src/C01.md").read_text()
start=s.index("El camino era inventado.")
end=s.index("—Dentro de unos días,",start)
excerpt=s[start:end].strip()
Path("samples/PASAJE.txt").write_text(excerpt+"\n")
p=[re.sub(r"^—","",x.strip()) for x in excerpt.split("\n\n") if x.strip()]
assert len(p)>5
clips=[]
for code,voice,name in [('A','ef_dora','Dora'),('B','em_alex','Alex'),('C','em_santa','Santa')]:
    parts=[]
    for text in p:
        x,sr=syn.create(text,voice=voice,speed=.95,lang="es")
        assert sr==24000 and len(x)>sr*.16 and len(x)<sr*32
        a=np.flatnonzero(np.abs(x)>.008)
        assert len(a)>10
        x=x[max(0,a[0]-int(sr*.07)):min(len(x),a[-1]+int(sr*.095))]
        parts.append(x);parts.append(np.zeros(int(sr*.19),dtype=np.float32))
    data=np.concatenate(parts)
    fn=Path('samples')/(code+'_'+name+'.mp3')
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','pipe:0','-af','loudnorm=I=-19:LRA=6:TP=-2','-ar','24000','-ac','1','-c:a','libmp3lame','-b:a','64k','-metadata',f'title=Muestra {code} · {name}','-metadata','album=El pequeño gran vendedor',str(fn)]
    subprocess.run(cmd,input=data.astype('<f4').tobytes(),check=True)
    subprocess.run(['ffmpeg','-v','error','-i',str(fn),'-f','null','-'],check=True)
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(fn)]))
    duration=float(info['format']['duration'])
    assert duration>=20 and duration<=95 and info['streams'][0]['channels']==1
    clips.append(dict(voice=voice,name=name,file=fn.name,seconds=round(duration,2),bytes=fn.stat().st_size,sha256=hashlib.sha256(fn.read_bytes()).hexdigest()))
    print(clips[-1],flush=True)
Path("samples/CONTROL.json").write_text(json.dumps(clips,ensure_ascii=False,indent=2)+"\n")
