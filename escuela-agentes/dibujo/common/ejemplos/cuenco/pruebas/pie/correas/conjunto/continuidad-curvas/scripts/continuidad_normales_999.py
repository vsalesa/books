"""Diagnostic only: curved-strip normals with orientation and continuity gates.
Usage: python continuidad_normales_999.py original.png SELECCION_999_ESTUDIO.png OUTPUT
"""
from pathlib import Path
import csv, sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.signal import find_peaks
# Guides are search corridors, not material labels. Negative sign points to dark.
# Scan along x except for the outer turn A4/C3, scanned along y.
GUIDES={
 'A1':('y',((927,307),(945,298),(962,292),(982,287)),1,9),
 'A4':('x',((334,1120),(344,1121),(354,1120),(367,1116)),1,8),
 'A5':('y',((1054,387),(1062,394),(1071,396),(1082,391)),1,7),
 'B3':('y',((1137,321),(1146,327),(1154,331),(1164,341)),1,7),
 'B4':('y',((1180,354),(1192,349),(1201,346),(1210,343)),1,7),
 'C3':('x',((216,1238),(226,1239),(237,1234),(244,1229)),0,7),
 'D4':('y',((1253,337),(1266,334),(1277,329),(1289,324)),1,8)
}
def normal_scan(gx,gy,p,n,t,sign,r):
    offsets=np.arange(-r,r+.25,.5)
    pts=np.array(p)[:,None,None]+np.array(n)[:,None,None]*offsets[None,None,:]+np.array(t)[:,None,None]*np.array([-1,0,1.])[:,None]
    coords=(pts[1]-175,pts[0]-876)
    xx=np.median(map_coordinates(gx,coords,order=1),axis=0)
    yy=np.median(map_coordinates(gy,coords,order=1),axis=0)
    q=xx*n[0]+yy*n[1]
    strength=sign*q if sign else abs(q)
    cosine=np.abs(q)/np.maximum(np.hypot(xx,yy),1e-6)
    idx=sorted((j for j in find_peaks(strength)[0] if 1<j<len(q)-2 and strength[j]>=4. and cosine[j]>=.80),key=lambda j:-strength[j])
    if not idx:return None,'weak_or_oblique'
    j=idx[0]
    if len(idx)>1 and strength[idx[1]]>=.82*strength[j]:return None,'competing'
    return (offsets[j], int(np.sign(q[j]))),'peak'
def stable(pair):
    (a,sa),(b,sb)=pair
    if not (a and b):return None, sa if not a else sb
    if a[1]!=b[1] or abs(a[0]-b[0])>1.5:return None,'scale_disagrees'
    return ((a[0]+b[0])/2,a[1]),'stable'
def run(ref,study,dest):
    d=Path(dest);d.mkdir(exist_ok=True,parents=True)
    b=Image.open(study).convert('RGB');assert b.size==(434,259)
    y,x=np.indices((259,434),dtype=float)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
    planes=[np.asarray(z.convert('L'),dtype=float) for z in (o,b)]
    sm=[[np.gradient(gaussian_filter(p,scale)) for scale in (.8,1.35)] for p in planes]
    out=[]
    for k,(mode,knots,sign,r) in GUIDES.items():
        s,q=map(np.asarray,zip(*knots));f=PchipInterpolator(s,q)
        sections=list(range(s[0],s[-1]+1,2))
        states=[]
        for j in sections:
            q,dp=float(f(j)),float(f.derivative()(j))
            if mode=='y': p=(j,q); t=np.array([1.,dp]);n=np.array([-dp,1.])
            else:p=(q,j); t=np.array([dp,1.]);n=np.array([1.,-dp])
            n/=np.linalg.norm(n);t/=np.linalg.norm(t)
            v=[stable([normal_scan(gx,gy,p,n,t,sign,r) for gy,gx in g]) for g in sm]
            (a,sa),(b_,sb)=v
            same=bool(a and b_ and a[1]==b_[1])
            delta=b_[0]-a[0] if same else None
            states.append((j,p,n,a,sa,b_,sb,same,delta))
        longest=0; streak=0; last=None
        for j,p,n,a,sa,b_,sb,same,delta in states:
            # Existing physical edges cannot be inferred through rejected stations.
            if not same:streak=0;last=None
            elif last is not None and max(abs(last[0]-a[0]),abs(last[1]-b_[0]))<=2.25:
                streak+=1;last=(a[0],b_[0])
            else:streak=1;last=(a[0],b_[0])
            longest=max(longest,streak)
            out.append((k,j,p,n,a,sa,b_,sb,same,delta,streak))
        print(k,len(states),sum(z[-2] for z in states),longest)
    with (d/'continuidad_normales_999.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['id','station','x','y','normal_x','normal_y','reference_offset','reference_sign','reference_status','study_offset','study_sign','study_status','paired','delta_999_minus_ref','local_run'])
        for k,j,p,n,a,sa,b_,sb,same,delta,streak in out:
            wr.writerow([k,j,*(round(x,3) for x in (*p,*n)),*(a or ('','')),sa,*(b_ or ('','')),sb,int(same),delta,streak])
    w,h=1340,914; canv=Image.new('RGB',(w,h),'#f4f0e9');d0=ImageDraw.Draw(canv)
    f=ImageFont.truetype('DejaVuSans.ttf',15);d0.text((12,8),'Curved probe corridors | cyan: original peaks · yellow: 999 peaks · all accepted pairs marked, not physical borders',font=f,fill='#232323')
    for col,(im,name) in enumerate(((o,'Original'),(b,'999'),(Image.blend(o,b,.5),'Original + 999 (50%)'))):
        x0=10+444*col;y0=542;full=im.copy();gg=ImageDraw.Draw(full)
        for k,j,p,n,a,sa,b_,sb,same,delta,streak in out:
            if not same: continue
            for z,c in [(a,'cyan'),(b_,'yellow')] if col==2 else ([(a,'cyan')] if col==0 else [(b_,'yellow')]):
                x,y=np.array(p)+n*z[0]-np.array([876,175])
                gg.ellipse((x-1,y-1,x+1,y+1),outline=c)
        canv.paste(full,(x0,y0+22));d0.text((x0,y0),name,font=f,fill='#232323')
        for row,k in enumerate(GUIDES):
            if k not in ('A4','B3','C3','D4'):continue
            local=[z for z in out if z[0]==k]
            ps=np.asarray([z[2] for z in local]); l,t=np.floor(ps.min(axis=0)).astype(int)-10;r,bot=np.ceil(ps.max(axis=0)).astype(int)+11
            Y=32+124*('A4','B3','C3','D4').index(k)
            window=full.crop((l-876,t-175,r-876,bot-175));sz=tuple(v*2 for v in window.size)
            canv.paste(window.resize(sz,Image.Resampling.NEAREST),(x0,Y+18));d0.text((x0,Y),k+' '+name,font=f,fill='#232323')
    canv.crop((0,0,w,834)).save(d/'CONTINUIDAD_NORMALES_999.jpg',quality=78,optimize=True)
if __name__=='__main__':run(*sys.argv[1:])
