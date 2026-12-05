#!/usr/bin/env python3
"""Comparación A/B de espacios antes del arranque; conserva la misma locución en ambas."""
from pathlib import Path
import ast, hashlib, json, math, re, subprocess
import numpy as np
from kokoro_onnx import Kokoro
import onnxruntime as ort
import score_voice as z
SR=z.SR;V='em_santa'; OUT=Path('apertura_eleccion');OUT.mkdir(exist_ok=True)
m=ast.parse(Path('producir.py').read_text())
exec(compile(ast.Module(body=[n for n in m.body if isinstance(n,ast.FunctionDef) and n.name in ('split','md_blocks')],type_ignores=[]),'segmentar','exec'))
o=ort.SessionOptions();o.intra_op_num_threads=2;o.inter_op_num_threads=1
session=ort.InferenceSession('model/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider'])
engine=Kokoro.from_session(session,'model/voices-v1.0.bin')
def read(t,s):
    key=hashlib.sha256(f'kokoro-v1.0:7d5df8ec:es:{V}:{s}:{t}'.encode()).hexdigest()
    f=Path('checkpoints')/(key+'.npy')
    if f.is_file():return np.load(f,allow_pickle=False)
    a=z.tts(engine,t,V,s)
    np.save(f,a,allow_pickle=False)
    return a
BOOKTITLE="El pequeño gran vendedor."
source=Path('src/C01.md').read_text(); title,scenes=md_blocks(source); paragraphs=scenes[0][:2]
speech=[[(read(t,.95),len(t.split())) for t in split(p)] for p in paragraphs]
nword=sum(w for p in speech for _,w in p)
assert 90<nword<130 and paragraphs[0].startswith('Aún no había salido el sol')
book=read(BOOKTITLE,.91)
chapter=read('Capítulo 1. '+title+'.',.92)
(OUT/'PASAJE.txt').write_text(BOOKTITLE+'\nCapítulo 1. '+title+'.\n\n'+'\n\n'.join(paragraphs)+'\n')
def contour(x,low,high):
    t=len(x)/SR
    def pitch(v): return 2**(v/12)
    at=[.20,.40,.63,.82]
    changes='; '.join(f'{t*k:.4f} rubberband pitch {pitch(low+(high-low)*k):.6f}' for k in at)
    filt=f"asendcmd=c='{changes}',rubberband=pitch={pitch(low):.6f}:formant=preserved:pitchq=consistency:transients=smooth"
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','pipe:0','-af',filt,'-f','f32le','pipe:1']
    b=subprocess.run(cmd,input=x.astype('<f4').tobytes(),stdout=subprocess.PIPE,check=True)
    y=np.frombuffer(b.stdout,dtype='<f4').copy()
    assert abs(len(y)-len(x))<SR*.15 and len(y)>SR*.1
    n=min(len(y)//4,180)
    y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n)
    return y
PAUSAS={',':.16,';':.31,':':.38,'.':.52,'?':.56,'!':.56,'…':.67,'párrafo':.88,'número de capítulo':1.10}
def director(p,i):
    text=re.sub(r'^—','',p)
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
    return out
def make(code,name,gap_book,gap_chapter,express=False):
    s=[];silences=[];pos=0; intro_end=0; chapter_sent=0
    def pause(seconds,label=None):
        nonlocal pos
        b=z.blank(seconds);s.append(b)
        if label:silences.append((label,pos,pos+len(b)))
        pos+=len(b)
    def add(x):
        nonlocal pos
        s.append(x);pos+=len(x)
    pause(3.2,'entrada')
    add(book);intro_end=pos
    pause(gap_book,'después del título del libro')
    add(read('Capítulo uno.',.91))
    pause(PAUSAS['número de capítulo'],'entre el número y el título del capítulo')
    add(read(title+'.',.90));chapter_sent=pos
    pause(gap_chapter,'después del título del capítulo')
    textstart=pos
    if not express:
        for p in speech:
            for i,(x,_) in enumerate(p):
                add(x)
                if i<len(p)-1:pause(.10)
            pause(.205)
    else:
        spoken=[]
        for i,p in enumerate(paragraphs):
            d=director(p,i)
            spoken.extend(t for t,*_ in d)
            for j,(t,spd,g,low,high) in enumerate(d):
                for part in split(t):add(contour(read(part,spd),low,high))
                if j+1<len(d) and g:pause(g)
            if i+1<len(paragraphs):pause(PAUSAS['párrafo'])
        assert re.sub(r'\s+',' '," ".join(spoken)).strip()==re.sub(r'\s+',' '," ".join(re.sub(r'^—','',p) for p in paragraphs)).strip()
    pause(3.8,'salida de muestra')
    v=np.concatenate(s)
    r=float(np.sqrt(np.mean(v[np.abs(v)>.012]**2)));v*=min(2.5,.143/max(.001,r))
    score=z.score(len(v)/SR)
    env=np.full(len(v),.15,np.float32)
    for _,a,b in silences:
        l=max(0,a-int(.5*SR));r=min(len(v),b+int(.55*SR))
        env[a:b]=1
        env[l:a]=np.maximum(env[l:a],np.linspace(.15,1,a-l,dtype=np.float32))
        env[b:r]=np.maximum(env[b:r],np.linspace(1,.15,r-b,dtype=np.float32))
    music=score*env[:,None]
    for _,a,b in silences:
        assert not np.any(v[a:b])
        assert float(np.sqrt(np.mean(music[a:b]**2)))>.003
    mix=v[:,None]+music
    cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0',
      '-af','acompressor=threshold=-17dB:ratio=1.5:attack=14:release=145:knee=4,loudnorm=I=-21.5:LRA=8:TP=-2.2',
      '-ar',str(SR),'-ac','2','-c:a','libmp3lame','-b:a','112k','-metadata','album=El pequeño gran vendedor',
      '-metadata','title='+name,str(OUT/(code+'.mp3'))]
    f=OUT/(code+'.mp3');subprocess.run(cmd,input=mix.astype('<f4').tobytes(),check=True)
    subprocess.run(['ffmpeg','-v','error','-i',str(f),'-f','null','-'],check=True)
    x=subprocess.run(['ffmpeg','-hide_banner','-i',str(f),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,check=True).stderr.decode()
    m=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',x); loud=re.findall(r'I:\s+(-?[\d.]+) LUFS',x)
    assert m and loud and float(m[-1])<-.3
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(f)]))
    return dict(audio=f.name,nombre=name,palabras_del_pasaje=nword,termina_titulo=round(intro_end/SR,3),termina_titulo_capitulo=round(chapter_sent/SR,3),comienza_texto=round(textstart/SR,3),
       duracion=round(d,2),gaps=[[k,round(a/SR,3),round(b/SR,3)] for k,a,b in silences],LUFS=float(loud[-1]),dBTP=float(m[-1]),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size)
takes=[
 make('F_Apertura_contendida','F · Apertura contenida',4,4.2,True),
 make('G_Apertura_con_aire','G · Apertura con aire',4.5,5,True),
 make('H_Apertura_amplia','H · Apertura amplia',5.5,6.3,True)]
assert all(x['gaps'][2][0]=='entre el número y el título del capítulo' for x in takes)
assert all(x['gaps'][3][2]-x['gaps'][3][1]>x['gaps'][1][2]-x['gaps'][1][1] for x in takes)
(OUT/'CONTROL.json').write_text(json.dumps(takes,ensure_ascii=False,indent=2)+"\n")
(OUT/'PERFIL_PAUSAS.json').write_text(json.dumps(PAUSAS,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(takes,ensure_ascii=False))
