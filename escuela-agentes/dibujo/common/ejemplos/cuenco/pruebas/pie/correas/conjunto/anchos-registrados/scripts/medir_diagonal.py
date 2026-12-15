"""Measure the visible projection along the B strap's diagonal on clean registered images."""
import csv
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from medir_bordes import sample,detect,X

# Direction from published, independently fixed B2 to B5 stations.
U=np.asarray((1185-1134,327-300),float)
U/=np.linalg.norm(U)
# Two broad search windows, one per interface: not estimates of endpoint positions.
ENDS=((1092,282),(1217,342))
WINDOWS=((-15,16),(-18,20))
TRAJECTORIES=(-9,0,9)

def station(cxcy,q):
    cx,cy=cxcy
    return (cx-q*U[1],cy+q*U[0],*U)

def projection(st,t):
    return float(np.dot(st[:2],U)+t)

def unique(profiles,bounds):
    a,st_a=detect(profiles,bounds,-1)
    b,st_b=detect(profiles,bounds,1)
    if a and b: return None,'two polarities'
    if a:return (*a,-1),'candidate'
    if b:return (*b,1),'candidate'
    return None,st_a+' / '+st_b

def run(original,base,candidate,dest):
    ims={'original':(original,True),'981':(base,None),'982':(candidate,None)}
    rows=[]
    for q in TRAJECTORIES:
        for i,(center,bounds) in enumerate(zip(ENDS,WINDOWS)):
            st=station(center,q)
            result={}
            for name,(im,trans) in ims.items():
                profiles=sample(im,st,[-2,-1,0,1,2],trans)
                value,reason=unique(profiles,bounds)
                result[name]=(value,reason)
            signs={r[0][2] for r in result.values() if r[0]}
            same=len(signs)==1 and all(r[0] for r in result.values())
            for name,(value,reason) in result.items():
                px='' if value is None else round(value[0],2)
                span='' if not same else round(projection(st,value[0]),2)
                rows.append([q,['near','far'][i],name,px,span,'candidate common' if same else reason if value is None else 'not homologous across all images'])
    with open(dest,'w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['lateral_offset','endpoint','image','candidate_offset_px','comparable_projected_px','status'])
        writer.writerows(rows)
    for row in rows: print(*row,sep="\t")
def diagram(original,base,out):
    yy,xx=np.indices(base.shape[:2],dtype=float)
    from scipy.ndimage import map_coordinates
    coords=(237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy)
    ref=np.uint8(np.clip(np.stack([map_coordinates(original[...,i],coords,order=1) for i in range(3)],-1)+.5,0,255))
    box=(190,70,380,195);scale=3
    W,H=(box[2]-box[0])*scale,(box[3]-box[1])*scale
    result=Image.new('RGB',(2*W,H+38),'#f8f2eb')
    d=ImageDraw.Draw(result)
    for i,(a,label) in enumerate(((ref,'Original'),(base,'982'))):
        x0=i*W
        im=Image.fromarray(np.uint8(a)).crop(box).resize((W,H),Image.Resampling.LANCZOS)
        ink=ImageDraw.Draw(im)
        def local(pos):return ((pos[0]-876-box[0])*scale,(pos[1]-175-box[1])*scale)
        for q in TRAJECTORIES:
            first=np.asarray(station(ENDS[0],q)[:2]);last=np.asarray(station(ENDS[1],q)[:2])
            ink.line((local(first),local(last)),fill='#d8f6f1',width=4)
            ink.line((local(first),local(last)),fill='#176f75',width=2)
            for pos in (first,last):
                x,y=local(pos);ink.ellipse((x-4,y-4,x+4,y+4),outline='#176f75',width=2)
        d.text((x0+8,7),label,fill='#38291f')
        result.paste(im,(x0,20))
    d.text((8,H+25),'Teal: diagnostic scan directions, not detected endpoints / guias, no bordes medidos',fill='#176f75')
    result.save(out,quality=95)

if __name__=="__main__":
    source,b,c,out=map(Path,sys.argv[1:5])
    read=lambda p:np.asarray(Image.open(p).convert("RGB"),float)
    original,base,candidate=map(read,(source,b,c))
    run(original,base,candidate,out)
    if len(sys.argv)>5: diagram(original,candidate,Path(sys.argv[5]))
