#!/usr/bin/env python3
"""Genera pistas completas de la novela con Santa. Ejecutar junto a 'src' y 'model'.
Uso: .kok/bin/python producir.py C01 C02 ... [Q16 Q17]
Requiere score_voice.py (funciones de síntesis y partitura), Kokoro ONNX 0.6.1, NumPy y FFmpeg.
"""
import json, hashlib, re, subprocess, sys, os
from pathlib import Path
import numpy as np
import score_voice as z
import onnxruntime as ort
from kokoro_onnx import Kokoro
SR=z.SR
V='em_santa'
TARGET=Path('out'); TARGET.mkdir(exist_ok=True)
o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1
sess=ort.InferenceSession('model/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider'])
syn=Kokoro.from_session(sess,'model/voices-v1.0.bin')
def split(line,maxlen=250):
    line=re.sub(r'^—','',line.strip().replace('*',''))
    line=re.sub(r'\s+',' ',line)
    words=line.split()
    if not words:return []
    chunks=[]; i=0
    while i<len(words):
        j=i; n=0
        while j<len(words) and n+len(words[j])+int(j>i)<=maxlen:
            n+=len(words[j])+int(j>i);j+=1
        if j==i:j+=1
        if j<len(words):
            cuts=[k for k in range(i+8,j) if words[k].rstrip('»”').endswith(('.',':',';','!','?',','))]
            if cuts:j=cuts[-1]+1
        chunks.append(" ".join(words[i:j]));i=j
    assert " ".join(chunks)==line
    return chunks
def rms(x):
    return float(np.sqrt(np.mean(x.astype(np.float64)**2)))
CACHE=Path('checkpoints'); CACHE.mkdir(exist_ok=True)
def synth(text,speed=.95):
    tag=hashlib.sha256(f'kokoro-v1.0:7d5df8ec:es:{V}:{speed}:{text}'.encode()).hexdigest()
    dest=CACHE/(tag+'.npy')
    if dest.exists():
        a=np.load(dest,allow_pickle=False)
        if a.ndim==1 and SR*.16<len(a)<SR*32 and np.isfinite(a).all():
            return a
    a=z.tts(syn,text,V,speed)
    if not np.isfinite(a).all():raise RuntimeError('No se puede guardar una locución no válida')
    temp=CACHE/(tag+'.'+str(os.getpid())+'.tmp.npy')
    np.save(temp,a,allow_pickle=False)
    os.replace(temp,dest)
    return a
def md_blocks(txt):
    p=[]; body=txt.splitlines()
    title=body[1].removeprefix('## ').strip()
    for block in re.split(r'(?m)^\s*\*\*\*\s*$',"\n".join(body[2:])):
        p.append([x.strip() for x in block.splitlines() if x.strip()])
    return title,p
def render(cid):
    data=Path('src')/(cid+'.md')
    target=TARGET/(cid+'.mp3')
    report=TARGET/(cid+'.json')
    if report.exists() and target.exists(): return
    title,scenes=md_blocks(data.read_text())
    assert all(scenes),cid
    out=[]; spans=[]; pauses=[]; used=[]; cursor=0
    def add_sil(sec,label=None):
        nonlocal cursor
        x=z.blank(sec)
        if label:pauses.append([label,cursor,cursor+len(x)])
        out.append(x);cursor+=len(x)
    def add_speech(text,speed=.95):
        nonlocal cursor
        x=synth(text,speed);assert len(x)>0
        spans.append([cursor,cursor+len(x)]);used.append(text)
        out.append(x);cursor+=len(x)
    add_sil(3.2 if cid=='C01' else 2.2,'entrada')
    if cid=='C01':
        add_speech('El pequeño gran vendedor.',.91);add_sil(2.05,'después del título')
    if cid.startswith('C'):
        add_speech(f'Capítulo {int(cid[1:])}. {title}.',.92)
    else:
        add_speech(title+'.',.92)
    add_sil(1.0)
    expected=[]
    for i,scene in enumerate(scenes):
        if i: add_sil(3.3,'cambio de escena')
        for line in scene:
            chunks=split(line); expected.extend(chunks)
            for k,sub in enumerate(chunks):
                add_speech(sub)
                if k<len(chunks)-1:add_sil(.10)
            add_sil(.205)
    assert used[-len(expected):]==expected and expected,cid
    add_sil(3.8,'salida')
    v=np.concatenate(out);del out
    portion=v[np.abs(v)>.012]
    v*=min(2.5,.143/max(.001,rms(portion)))
    score=np.empty((len(v),2),np.float32)
    # Landmarks loud enough to bridge scenes; the bed becomes almost inaudible in long stretches.
    for a in range(0,len(v),SR*64):
        b=min(len(v),a+SR*64)
        s=z.score(max(4,(b-a)/SR))[:b-a]
        score[a:b]=s
    env=np.full(len(v),.15,np.float32)
    for _,a,b in pauses:
        start=max(0,a-int(.5*SR));stop=min(len(v),b+int(.55*SR))
        env[a:b]=1
        env[start:a]=np.maximum(env[start:a],np.linspace(.15,1,a-start,dtype=np.float32))
        env[b:stop]=np.maximum(env[b:stop],np.linspace(1,.15,stop-b,dtype=np.float32))
    # Ease the background down with each voice segment; do not put gaps inside dialogue.
    for a,b in spans:env[a:b]=np.minimum(env[a:b],.24)
    music=score*env[:,None]
    mix=v[:,None]+music
    # Preserve the same intensity as the chosen preview without clipping peaks.
    filt='acompressor=threshold=-17dB:ratio=1.5:attack=14:release=145:knee=4,loudnorm=I=-21.5:LRA=8:TP=-2.2'
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-af',filt,'-ar',str(SR),'-ac','2','-c:a','libmp3lame','-b:a','64k','-metadata','album=El pequeño gran vendedor','-metadata','title='+title,'-metadata','track='+str(int(cid[1:])),str(target)]
    subprocess.run(cmd,input=mix.astype('<f4').tobytes(),check=True)
    subprocess.run(['ffmpeg','-v','error','-i',str(target),'-f','null','-'],check=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(target)]))
    words=len(" ".join(expected).split());rate=60*words/d
    assert 95<rate<235,(cid,rate,d,words)
    for _,a,b in pauses:
        assert not np.any(v[a:b])
        assert rms(music[a:b])>.002
    raw=subprocess.run(['ffmpeg','-hide_banner','-i',str(target),'-af','ebur128=peak=true','-f','null','-'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True).stderr.decode()
    m=re.findall(r'Peak:\s+(-?\d+(?:\.\d+)?) dBFS',raw)
    assert m and float(m[-1])<-.3,(cid,m)
    row=dict(id=cid,titulo=title,fuente_SHA256=hashlib.sha256(data.read_bytes()).hexdigest(),voz=V,segundos=round(d,2),palabras=words,locuciones=len(expected),Pico_dBTP=float(m[-1]),solo_musica=[[k,round(a/SR,2),round(b/SR,2)] for k,a,b in pauses],bytes=target.stat().st_size,sha256=hashlib.sha256(target.read_bytes()).hexdigest())
    report.write_text(json.dumps(row,ensure_ascii=False,indent=2)+"\n")
    print(cid,round(d,2),round(rate,1),row['bytes'],flush=True)
for chapter in sys.argv[1:]:
    render(chapter)
