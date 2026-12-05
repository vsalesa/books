#!/usr/bin/env python3
"""Verify the seventeen rendered tracks against source and release controls.
Use: python validar_entrega.py src out. Reads, does not alter, the MP3s.
"""
import json, hashlib, subprocess, sys
from pathlib import Path
src,out=map(Path,sys.argv[1:3])
expected=[f'C{i:02}' for i in range(1,16)]+['Q16','Q17']
rows=[]
for k in expected:
    source=src/(k+'.md'); audio=out/(k+'.mp3'); control=out/(k+'.json')
    r=json.loads(control.read_text())
    assert r['id']==k and r['voz']=='em_santa' and r['segundos']>0 and r['Pico_dBTP']<0
    assert hashlib.sha256(source.read_bytes()).hexdigest()==r['fuente_SHA256']
    assert hashlib.sha256(audio.read_bytes()).hexdigest()==r['sha256']
    assert audio.stat().st_size==r['bytes']
    p=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(audio)]))
    st=p['streams'][0]
    assert len(p['streams'])==1 and st['codec_name']=='mp3' and st['sample_rate']=='24000' and st['channels']==2
    assert int(p['format']['tags']['track'])==int(k[1:])
    assert abs(float(p['format']['duration'])-r['segundos'])<.01
    subprocess.run(['ffmpeg','-v','error','-i',str(audio),'-f','null','-'],check=True)
    s=r['solo_musica']
    assert s[0][0]=='entrada' and s[-1][0]=='salida' and all(0<=a<b<=r['segundos'] for _,a,b in s)
    assert (k!='C01') or any(label=='después del título' for label,_,_ in s)
    rows.append(r)
print(json.dumps(dict(pistas=len(rows),capitulos=15,segundos=sum(r['segundos'] for r in rows),segundos_novela=sum(r['segundos'] for r in rows[:15]),palabras_novela=sum(r['palabras'] for r in rows[:15]),pico_maximo=max(r['Pico_dBTP'] for r in rows),bytes=sum(r['bytes'] for r in rows)),ensure_ascii=False))
