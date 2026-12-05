#!/usr/bin/env python3
"""Tres maquetas con locución de título y música original, a elegir antes de producir el libro.
Ejecutar con kokoro-onnx==0.6.1, NumPy y FFmpeg. Entrada: samples/PASAJE.txt.
No hay muestras musicales de terceros: síntesis aditiva y partitura original abajo.
"""
from pathlib import Path
import math, re, subprocess, json, hashlib
import numpy as np
import onnxruntime as ort
from kokoro_onnx import Kokoro
SR=24000
TAU=2*np.pi
out=Path('mezclas'); out.mkdir(exist_ok=True)
opt=ort.SessionOptions();opt.intra_op_num_threads=3;opt.inter_op_num_threads=1
def run(args,data):
    subprocess.run(args,input=data.astype('<f4').tobytes(),check=True)
def mp3(fn,data,tag):
    run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-c:a','libmp3lame','-b:a','112k','-metadata','album=El pequeño gran vendedor','-metadata','title='+tag,str(fn)],data)
    subprocess.run(['ffmpeg','-v','error','-i',str(fn),'-f','null','-'],check=True)
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(fn)]))
def score(seconds):
    y=np.zeros((round(seconds*SR),2),np.float32)
    beat=60/76.
    # Dm(add9), F/A, Gm, Dm/F, Bb(add2), Gm, A(sus4), Dm.
    harmony=[(50,57,62,65,69,76),(45,57,60,65,69,72),(43,55,62,67,70,74),(41,53,57,62,65,69),
       (46,53,58,62,65,72),(43,55,58,62,67,74),(45,52,57,62,64,69),(50,57,62,65,69,74)]
    motive=[(0.7,69,0.65),(1.54,72,0.36),(2.07,74,0.56),(3.36,69,0.58),
        (5.18,65,0.70),(6.37,67,0.75),(8.2,74,0.72),(9.42,72,0.55),(10.08,69,1.30),
        (13.7,65,0.90),(15.96,64,0.78),(17.10,62,1.75)]
    def voice(at,n,lev,pan,dur=1.6,kind='pluck'):
        ix=round(at*SR); ln=min(round(dur*SR),len(y)-ix)
        if ln<=0: return
        t=np.arange(ln,dtype=np.float32)/SR; hz=440*2**((n-69)/12)
        z=np.zeros_like(t); attack=1-np.exp(-t*(300 if kind=='pluck' else 17))
        if kind=='pluck':
            for k in range(1,11):
                a=(.38+.62*abs(np.sin(np.pi*.22*k)))/k**1.64
                z+=a*np.sin(TAU*hz*(k+0.00022*k*k)*t+(.13*k))*np.exp(-t*(2+.65*k))
            z*=attack
        else:
            wobble=.105*np.sin(TAU*4.45*t)
            for k,a in enumerate((.74,.22,.07,.027),1):
                z+=a*np.sin(TAU*hz*k*t+wobble*k+.07*k)
            z*=attack*np.exp(-t*.28)
        z*=lev*np.clip((dur-t)/(.28 if kind=='wind' else .17),0,1)
        y[ix:ix+ln,0]+=z*np.sqrt((1-pan)*.5)
        y[ix:ix+ln,1]+=z*np.sqrt((1+pan)*.5)
    for bar in range(math.ceil(seconds/(3*beat))):
        if bar*3*beat>seconds:break
        notes=harmony[bar%len(harmony)]
        for idx,(pos,tone,power,pan) in enumerate([(0,0,.58,-.19),(.5,2,.19,.28),(1,3,.27,-.28),(1.5,4,.19,.33),(2,1,.34,-.10),(2.5,5,.16,.29)]):
            voice((bar*3+pos)*beat,notes[tone],power,pan,2.1 if idx==0 else 1.35)
    every=24*beat
    for rep in range(math.ceil(seconds/every)):
        for t,n,d in motive:
            voice(rep*every+t,n,.115,.20,d,'wind')
    z=y.copy()
    for seconds_d,amp in [(0.043,.18),(0.081,.11),(0.143,.085),(0.218,.06),(.321,.038),(.447,.022)]:
        k=int(seconds_d*SR);y[k:]+=amp*z[:-k,::-1]
    y*=.055/max(1e-5,float(np.sqrt(np.mean(y**2))))
    fadein=int(.75*SR);fadeout=int(2.15*SR)
    y[:fadein]*=np.linspace(0,1,fadein,dtype=np.float32)[:,None]
    y[-fadeout:]*=np.linspace(1,0,fadeout,dtype=np.float32)[:,None]
    return y
def tts(syn,text,voice,speed=.95):
    x,sr=syn.create(text,voice=voice,speed=speed,lang="es")
    assert sr==SR and len(x)>SR*.16 and len(x)<SR*32
    a=np.flatnonzero(np.abs(x)>.008)
    assert len(a)>10
    x=x[max(0,a[0]-int(sr*.07)):min(len(x),a[-1]+int(sr*.095))]
    edge=int(.012*SR)
    x[:edge]*=np.linspace(0,1,edge);x[-edge:]*=np.linspace(1,0,edge)
    return x
def blank(seconds):
    return np.zeros(round(SR*seconds),np.float32)
