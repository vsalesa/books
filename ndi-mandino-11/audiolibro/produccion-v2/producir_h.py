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
TARGET=Path('out-h'); TARGET.mkdir(exist_ok=True)
o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1
sess=ort.InferenceSession('model/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider'])
syn=Kokoro.from_session(sess,'model/voices-v1.0.bin')
def split(line,maxlen=250,keep_dash=False):
    line=line.strip().replace('*','')
    if not keep_dash:line=re.sub(r'^—','',line)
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
def contour(x,low,high):
    t=len(x)/SR
    def pitch(v): return 2**(v/12)
    at=[.20,.40,.63,.82]
    changes='; '.join(f'{t*k:.4f} rubberband pitch {pitch(low+(high-low)*k):.6f}' for k in at)
    filt=f"asendcmd=c='{changes}',rubberband=pitch={pitch(low):.6f}:formant=preserved:pitchq=consistency:transients=smooth"
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','pipe:0','-af',filt,'-f','f32le','pipe:1']
    b=subprocess.run(cmd,input=x.astype('<f4').tobytes(),stdout=subprocess.PIPE,check=True)
    y=np.frombuffer(b.stdout,dtype='<f4').copy()
    if abs(len(y)-len(x))>=SR*.15 or len(y)<=SR*.1 or not np.isfinite(y).all():return x
    n=min(len(y)//4,180)
    y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n)
    return y
PAUSAS={',':.16,';':.31,':':.38,'.':.52,'?':.56,'!':.56,'…':.67,'párrafo':.88,'número de capítulo':1.10}
def director(p,i):
    text=' '.join(re.sub(r'^—','',p.replace('*','').strip()).split())
    pattern=r'(?:[.]{2,}|[.;,:?!…])[»”"]*(?=\s|$)'
    out=[]; pos=0
    for m in re.finditer(pattern,text):
        s=text[pos:m.end()].strip();pos=m.end()
        if not s:continue
        mark=m.group()[0]
        if m.group().startswith('..'):mark='…'
        base=.88 if i%2==0 else .90
        if mark in '?!': lo,hi,base=(-.16,1.08,.90) if mark=='?' else (.48,-.17,.92)
        elif s.lower().startswith('probablemente'):lo,hi,base=-.32,-.22,.93
        elif mark in ('.','…'):lo,hi,base=.18,-.60,.84 if len(s.split())<10 else .88
        elif mark==',':lo,hi=.05,.28
        else:lo,hi=.24,-.14
        out.append((s,base,PAUSAS[mark],lo,hi))
    if text[pos:].strip():out.append((text[pos:].strip(),.88,0,.14,-.25))
    assert " ".join(x[0] for x in out)==text
    # Keep short comma phrases attached to the following words outside the opening sample.
    if i>=2:
        joined=[]; pending=''
        for t,spd,g,lo,hi in out:
            t=(pending+' '+t).strip();pending=''
            if t.endswith(',') and len(t.split())<5:
                pending=t;continue
            joined.append((t,spd,g,lo,hi))
        if pending:joined.append((pending,.90,0,.1,.1))
        out=joined
    assert " ".join(x[0] for x in out)==text
    return out

NUMEROS='cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince'.split()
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
    def add_speech(text,speed=.95,shape=None):
        nonlocal cursor
        x=synth(text,speed);assert len(x)>0
        if shape and len(x)>SR*.6: x=contour(x,*shape)
        spans.append([cursor,cursor+len(x)]);used.append(text)
        out.append(x);cursor+=len(x)
    add_sil(3.2 if cid=='C01' else 2.2,'entrada')
    if cid=='C01':
        add_speech('El pequeño gran vendedor.',.91);add_sil(5.5,'después del título del libro')
    if cid.startswith('C'):
        add_speech('Capítulo '+NUMEROS[int(cid[1:])]+'.',.91)
        add_sil(1.10,'entre el número y el título del capítulo')
    final_title=title if title.endswith(('.', '!', '?', '…')) else title+'.'
    add_speech(final_title,.90)
    add_sil(6.3,'después del título del capítulo' if cid.startswith('C') else 'después del título')
    expected=[]; original=[]
    for i,scene in enumerate(scenes):
        if i: add_sil(3.3,'cambio de escena')
        for li,line in enumerate(scene):
            original.extend(split(line))
            px=li if cid=='C01' and i==0 else li+2
            chunks=director(line,px)
            for k,(t,spd,g,low,high) in enumerate(chunks):
                parts=split(t,keep_dash=True)
                for q,sub in enumerate(parts):
                    expected.append(sub);add_speech(sub,spd,(low,high))
                    if q+1<len(parts):add_sil(.10)
                if k+1<len(chunks) and g:add_sil(g)
            if li+1<len(scene):add_sil(.88)
    # Scene and chapter pauses replace, rather than stack on, the last paragraph break.
    assert " ".join(used[-len(expected):])==" ".join(original) and expected,cid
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
    tmp=target.with_name(target.stem+'.tmp.mp3')
    cmd[-1]=str(tmp)
    subprocess.run(cmd,input=mix.astype('<f4').tobytes(),check=True)
    os.replace(tmp,target)
    subprocess.run(['ffmpeg','-v','error','-i',str(target),'-f','null','-'],check=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(target)]))
    words=len(" ".join(expected).split());rate=60*words/d
    assert 50<rate<200,(cid,rate,d,words)
    for _,a,b in pauses:
        assert not np.any(v[a:b])
        assert rms(music[a:b])>.002
    raw=subprocess.run(['ffmpeg','-hide_banner','-i',str(target),'-af','ebur128=peak=true','-f','null','-'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True).stderr.decode()
    m=re.findall(r'Peak:\s+(-?\d+(?:\.\d+)?) dBFS',raw)
    assert m and float(m[-1])<-.3,(cid,m)
    row=dict(id=cid,titulo=title,fuente_SHA256=hashlib.sha256(data.read_bytes()).hexdigest(),voz=V,segundos=round(d,2),palabras=words,locuciones=len(expected),Pico_dBTP=float(m[-1]),solo_musica=[[k,round(a/SR,2),round(b/SR,2)] for k,a,b in pauses],bytes=target.stat().st_size,sha256=hashlib.sha256(target.read_bytes()).hexdigest())
    tmp_report=report.with_suffix(".tmp")
    tmp_report.write_text(json.dumps(row,ensure_ascii=False,indent=2)+"\n")
    os.replace(tmp_report,report)
    print(cid,round(d,2),round(rate,1),row['bytes'],flush=True)
for chapter in sys.argv[1:]:
    render(chapter)
