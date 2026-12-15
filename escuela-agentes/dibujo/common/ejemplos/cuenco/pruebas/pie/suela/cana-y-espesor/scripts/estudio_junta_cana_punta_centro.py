"""Repaint two sole junctions across both planes, from marks on registered reference."""
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
from scipy.interpolate import PchipInterpolator
from estudio_haces_punta_centro import source

W=np.array([.213,.715,.072])
# Visually marked crests, not maxima over all surface classes.
TOE=[(919,400),(926,401),(935,403),(942,404),(951,405),(959,406),(966,407),(976,407),(985,408)]
MID=[(1048,399),(1057,398),(1066,397),(1074,396),(1084,393),(1094,390),(1104,386),(1116,381)]
def main():
 h=source(*sys.argv[1:4]);g=h['g'];b,r=h['base'],h['ref']
 a=np.asarray(b,dtype=float); L=a@W; x,y,top,wall,shelf=[g[k] for k in ('X','Y','top','wall','shelf')]
 v=g['v']
 # The old stitch gap was excluded by both painting masks. Allow that
 # interval, but nowhere above the footbed or beyond the outer sidewall.
 near=(y>=top-2.4)&(y<=top+3.1)
 keep=(np.maximum.reduce([h[k] for k in ('A','B','C','D')])==0)&((wall>0)|(shelf>0)|near)&(v<.78)
 def taper(t,a,b,w):
    z=np.clip(np.minimum((t-a)/w,(b-t)/w),0,1)
    return z*z*(3-2*z)
 def G(t,s):return np.exp(-.5*(t/s)**2)
 hf=np.clip(L-gaussian_filter(L,.88),-10,10)
 def patch(marks,mid=False):
    xx,yy=map(np.array,zip(*marks)); envelope=taper(x,xx[0],xx[-1],7)*keep
    p=PchipInterpolator(xx,yy)(np.clip(x,xx[0],xx[-1]))
    old=y-top; z=y-p
    # Merge the old, excessively regular dark seam with the reconstructed
    # lip before drawing the short worn crest. Samples and tones are from
    # the study; the reference is not an input to pixel production.
    feath=G(old,2.1 if not mid else 2.7)*envelope
    target=(177+.48*hf) if not mid else (172+.47*hf)
    repair=feath*(target-L)
    gates=np.zeros_like(L); decline=gates.copy()
    spans=[(922,929,1.10,1.0),(932,943,.88,.77),(946,958,.75,1.2),(963,972,.93,1.05),(976,983,.79,.60)] if not mid else [
        (1049,1057,.78,1.5),(1060,1072,1.05,.75),(1075,1086,.64,1.14),
        (1090,1100,.98,1.0),(1104,1114,1.10,1.4)]
    for s,e,amp,thick in spans:
        along=taper(x,s,e,min(3,(e-s)*.30))
        center=(x-(s+e)*.5)*(.12 if mid else -.12)
        gates=np.maximum(gates,amp*along*G(z-center-.05,thick+.45))
        decline=np.maximum(decline,amp*along*G(z-center-2.7,thick+1.00))
    ledge=keep*(27*gates-20*decline)+envelope*G(z+1.8,2.7)*5
    return repair,ledge
 f,fs=patch(TOE);m,ms=patch(MID,True)
 trials=[]
 for n,(w1,w2,w3,w4) in {866:(1,0,1,0),867:(0,1,0,1),868:(1,1,0,0),869:(1,1,1,1),870:(1,1,1.32,1.28)}.items():
    z=w1*f+w2*m+w3*fs+w4*ms
    q=np.uint8(np.rint(np.clip(a+z[...,None]*np.array([.98,1.,1.02]),0,255)))
    d=np.any(q!=a,axis=-1);assert not np.any(d&~keep)
    print(n,int(d.sum()),int((d&(x<1020)).sum()),int((d&(x>=1020)).sum()),
          int((d&(wall==0)&(shelf==0)).sum()),round(float(np.median(q[wall>.15]@W)),2),round(float(np.median(q[shelf>.4]@W)),2))
    trials.append((str(n),Image.fromarray(q)))
 assert len({m.tobytes() for _,m in trials})==5
 chosen=trials[3][1]
 box=(905,377,1122,431)
 crop=lambda im,box:im.crop(tuple(v-(876 if j%2==0 else 175) for j,v in enumerate(box)))
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
 grid=Image.new('RGB',(960,885),'#f4ede3')
 for j,(label,im) in enumerate([('Original',r),('690',b)]+trials+[('869 / Original · 50 %',Image.blend(chosen,r,.5))]):
    xx,yy=j%3*320,j//3*295
    ImageDraw.Draw(grid).text((xx+4,yy+4),label,fill='#38291f',font=font)
    grid.paste(im.resize((311,186),Image.Resampling.LANCZOS),(xx+4,yy+24))
    grid.paste(crop(im,box).resize((300,75),Image.Resampling.NEAREST),(xx+4,yy+215))
 grid.save('PIE_SUELA_JUNTA_PUNTA_CENTRO_COTEJO.jpg',quality=90,optimize=True)
 red=np.asarray(b).copy();red[np.any(red!=np.asarray(chosen),axis=-1)]=[232,28,47]
 panel=Image.new('RGB',(920,244),'#f4ede3')
 for row,(tag,box) in enumerate([('Punta / Toe',(916,393,990,431)),('Centro / Middle',(1045,377,1121,410))]):
    ImageDraw.Draw(panel).text((4,row*122+3),tag,fill='#38291f',font=font)
    for j,(label,im) in enumerate([('Original',r),('690',b),('869',chosen),('Rojo / Red vs 690',Image.fromarray(red))]):
        ImageDraw.Draw(panel).text((j*230+5,row*122+22),label,fill='#38291f',font=font)
        q=crop(im,box)
        panel.paste(q.resize((q.width*3,q.height*2),Image.Resampling.NEAREST),(j*230,row*122+42))
 panel.save('PIE_SUELA_JUNTA_PUNTA_CENTRO_MICRORRECORTES.png',optimize=True)

if __name__=='__main__':main()
