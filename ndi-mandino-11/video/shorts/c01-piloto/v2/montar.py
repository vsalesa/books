"""Montaje C01 con desplazamiento y movimiento local; Python/Pillow/FFmpeg.
Ejecutar en el directorio que contiene cuatro cuadros p01.jpg ... p04.jpg,
locucion.json y mezcla-santa.wav (generados con locutar.py).
"""
import math,json,random,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps

dir=Path(__file__).resolve().parent
script=json.loads((dir/'locucion.json').read_text())
FPS=24; W,H=720,1280; d=script['segundos']
clips=script['locuciones']
cuts=[0]+[next(x['desde'] for x in clips if x['plano']==i)-.12 for i in [1,2,3]]+[d]
frames=[ImageOps.fit(Image.open(dir/f'p{i:02}.jpg').convert('RGB'),(W,H),Image.Resampling.LANCZOS) for i in range(1,5)]
font=lambda n,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
serif=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',52)
subtitle=font(32); tag=font(18,True); hook=font(39,True)
rng=random.Random(384)
dust=[(rng.random(),rng.random(),rng.uniform(.7,1.8),rng.random()*6.28) for _ in range(36)]
def ease(x):return .5-.5*math.cos(math.pi*max(0,min(1,x)))
def warp(im,i,t,p):
    z=(1.03,1.06,1.04,1.11)[i]+(.08,.095,.15,-.06)[i]*ease(p)
    panx=(17,-13,15,-9)[i]*math.sin(math.pi*p/2)
    pany=(-9,10,-10,-9)[i]*math.sin(math.pi*p/2)
    locs=[(.48,.53,.45,.28,5.6,2.4),(.45,.63,.24,.27,6.1,2.0),(.42,.54,.30,.32,4.0,1.9),(.46,.61,.32,.32,3.8,1.8)]
    cx,cy,sx,sy,ax,ay=locs[i]
    def xy(x,y):
        rx=x/W;ry=y/H
        # Depth-dependent offsets and a second independent local deformation.
        front=ease((ry-.38)/.62)
        fx= panx*(.42+.78*front)
        fy= pany*(.55+.58*front)
        band=math.exp(-((ry-cy)/sy)**2-((rx-cx)/sx)**2)
        phase=2*math.pi*t/(2.4+i*.34)
        if i==0:
            fx+=ax*band*math.sin(phase+ry*79)
            fy+=ay*band*math.sin(phase*1.12+rx*14)
        else:
            fx+=ax*band*math.sin(phase+rx*2+ry*1.1)
            fy+=ay*band*math.sin(phase*.66+rx*2)
        return (max(0,min(W-1,(x-W/2)/z+W/2+fx)),max(0,min(H-1,(y-H/2)/z+H/2+fy)))
    mesh=[]
    for y in range(0,H,80):
        for x in range(0,W,60):
            a,b=min(x+60,W),min(y+80,H)
            mesh.append(((x,y,a,b),xy(x,y)+xy(x,b)+xy(a,b)+xy(a,y)))
    return im.transform((W,H),Image.Transform.MESH,mesh,Image.Resampling.BICUBIC)
def wrap(txt,maxwidth,font):
    words=txt.split(); out=[]; s=''
    for w in words:
        if s and font.getlength(s+' '+w)>maxwidth:out.append(s);s=w
        else:s=(s+' '+w).strip()
    if s:out.append(s)
    return out
def panel(draw,lines,y,ft,alpha=196,pad=21):
    ht=sum(ft.getbbox(l)[3]-ft.getbbox(l)[1]+10 for l in lines)
    wide=max(ft.getlength(l) for l in lines)
    draw.rounded_rectangle((W/2-wide/2-pad,y-12,W/2+wide/2+pad,y+ht+10),12, fill=(26,24,21,alpha))
    for l in lines:
        draw.text((W/2,y),l,fill=(250,247,239),font=ft,anchor='mt',stroke_width=0)
        y+=ft.getbbox(l)[3]-ft.getbbox(l)[1]+10
def render(t):
    i=next((k for k in range(4) if cuts[k]<=t<cuts[k+1]),3)
    at=t-cuts[i]; p=at/(cuts[i+1]-cuts[i]); im=warp(frames[i],i,at,p)
    if i and at<.28:
        prev=warp(frames[i-1],i-1,cuts[i]-cuts[i-1],1)
        im=Image.blend(prev,im,ease(at/.28))
    draw=ImageDraw.Draw(im,'RGBA')
    for x,y,r,ph in dust:
        if i==0: yy=H*(.49+.26*y)+2.4*math.sin(at*2+ph);xx=W*((x+at*.012)%1)
        else: yy=H*((y-at*.018)%1);xx=W*(x+.021*math.sin(at*.65+ph))
        a=int((.5+.5*math.sin(ph+at*1.4))*(54 if i else 35))
        if i==0:draw.line((xx,yy,xx+5*r,yy),fill=(255,250,237,a),width=1)
        else:draw.ellipse((xx-r,yy-r,xx+r,yy+r),fill=(255,248,232,a))
    first=clips[3]['desde']
    if t<first-.18:
        panel(draw,['El pequeño','gran vendedor'],126,serif,186,23)
        panel(draw,['CAPÍTULO 1 · MÁS ALLÁ DE LA PUERTA'],275,tag,183,17)
    else:
        draw.rounded_rectangle((52,93,191,126),7,fill=(23,21,19,174))
        draw.text((64,100),'CAPÍTULO 1',font=tag,fill=(250,247,239))
        cue=next((x for x in clips[3:] if x['desde']-.08<=t<=x['hasta']+.08),None)
        if cue:panel(draw,wrap(cue['texto'],535,subtitle),918,subtitle)
        if clips[-1]['hasta']+.36<t:panel(draw,['Escucha el capítulo 1'],935,hook,185)
    return im
p=subprocess.Popen(['ffmpeg','-hide_banner','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-i',str(dir/'mezcla-santa.wav'),'-c:v','libx264','-preset','veryfast','-crf','25','-maxrate','1600k','-bufsize','3200k','-pix_fmt','yuv420p','-c:a','aac','-b:a','112k','-movflags','+faststart','-map','0:v:0','-map','1:a:0','-shortest',str(dir/'C01_SHORT_SANTA_V2.mp4')],stdin=subprocess.PIPE)
try:
    for frame in range(round(d*FPS)):
        t=frame/FPS
        im=render(t)
        p.stdin.write(im.tobytes())
finally:
    p.stdin.close()
if p.wait():raise SystemExit(p.returncode)
print('Plano/cortes:',[round(t,2) for t in cuts])
