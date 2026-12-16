"""Diagnostic tracks, not material labels. Usage: python seguir_bordes_992.py ORIGINAL.png ENCAJES_992_ESTUDIO.png OUT"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter1d,map_coordinates
from scipy.signal import find_peaks
# ID, scan axis, range of stations, approximate non-binding corridor, sign, comparison bounds.
CONFIG={
 'A2':('y',range(1019,1077,3),[(1019,249),(1047,249),(1076,266)],13,-1,(1007,229,1090,292)),
 'A4':('x',range(332,374,3),[(332,1114),(350,1118),(374,1114)],9,1,(1093,327,1136,380)),
 'C1':('y',range(1143,1186,3),[(1143,179),(1164,190),(1185,199)],8,-1,(1136,175,1192,220)),
 'C2':('y',range(1148,1213,3),[(1148,209),(1202,231),(1213,237)],10,1,(1140,195,1221,249)),
 'D1':('x',range(236,279,3),[(236,1274),(251,1280),(278,1292)],10,1,(1248,231,1306,284)),
 'D3':('x',range(297,327,3),[(297,1275),(309,1274),(326,1264)],8,-1,(1247,291,1290,333))
}
def paths(rows,centers,continuity):
    # Viterbi with missing alternatives instead of snapping to an unrelated peak.
    scores=np.array([v[1] for v in rows[0]])
    back=[]
    for i,r in enumerate(rows[1:],1):
        curr=np.array([item[1] for item in r]);prev=rows[i-1]
        costs=[]
        ds=centers[i]-centers[i-1]
        for x,_ in r:
            line=[]
            for px,_ in prev:
                if x is None or px is None: line.append(1.05 if x!=px else .4)
                else:line.append(continuity*abs((x-px)-ds)**1.35)
            costs.append(line)
        obj=scores[None,:]-np.asarray(costs)
        ranks=np.argmax(obj,axis=1);scores=curr+obj[np.arange(len(r)),ranks];back.append(ranks)
    k=int(np.argmax(scores)); trail=[rows[-1][k][0]]
    for i in range(len(rows)-2,-1,-1):
        k=back[i][k];trail.append(rows[i][k][0])
    return trail[::-1]
def hypotheses(img,axis,stations,centers,radius,polarity,sigma):
    entries=[]
    for station,center in zip(stations,centers):
        a,b=int(center-radius),int(center+radius+1)
        if axis=='x':v=img[station-175,a-876:b-876];offset=a
        else:
            offset=max(a,175);v=img[offset-175:b-175,station-876]
        g=polarity*np.gradient(gaussian_filter1d(v,sigma))
        found=[]
        for i in find_peaks(g)[0]:
            if 1<i<len(g)-2 and g[i]>=6:
                found.append((i+offset,float(1.0+np.log(g[i]/6))-0.015*abs(i+offset-center)))
        entries.append([(None,0.65)]+found)
    return entries
def run(ref,study,dest):
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
    b=Image.open(study).convert('RGB');assert b.size==(434,259)
    raw=np.asarray(Image.open(ref).convert('RGB')); y,x=np.indices((259,434),dtype=float)
    xy=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],-1))
    images=(o,b,Image.blend(o,b,.5))
    grays=[np.asarray(z.convert('L'),dtype=float) for z in images[:2]]
    z=Image.new('RGB',(890,1320),'#f4f0e9')
    font=ImageFont.truetype('DejaVuSans.ttf',14);d=ImageDraw.Draw(z)
    d.text((8,5),'Tracked transitions in clean images; dots survive four parameter settings. No width or material inferred.',fill='#232323',font=font)
    with (dest/'trayectorias_992.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['id','station','axis','original','study','study_minus_original','original_tracks','study_tracks'])
        for index,(key,(axis,steps,guide,radius,sign,box)) in enumerate(CONFIG.items()):
            points=list(steps);centers=np.interp(points,*zip(*guide))
            l,t,r,bot=box
            panels=[im.crop((l-876,t-175,r-876,bot-175)).resize(((r-l)*3,(bot-t)*3),Image.Resampling.NEAREST) for im in images]
            ensemble=[]
            for gray in grays:
                traces=[paths(hypotheses(gray,axis,points,centers,radius,sign,s),centers,lam) for s in (.9,1.5) for lam in (.14,.48)]
                ensemble.append(list(zip(*traces)))
            for index2,station in enumerate(points):
                finals=[];tunings=[]
                for idx,traces in enumerate(ensemble):
                    h=traces[index2]
                    stable=all(v is not None for v in h) and max(h)-min(h)<=1
                    edge=float(np.median(h)) if stable else None
                    finals.append(edge);tunings.append('|'.join('-' if v is None else str(v) for v in h))
                    if edge is not None:
                        xx,yy=(edge,station) if axis=='x' else (station,edge)
                        u=(xx-l)*3;v=(yy-t)*3
                        for j in (idx,2):
                            ImageDraw.Draw(panels[j]).ellipse((u-2,v-2,u+2,v+2),outline=('cyan','yellow')[idx],width=1)
                wr.writerow([key,station,axis,*finals,None if None in finals else finals[1]-finals[0],*tunings])
            for i,(pic,title) in enumerate(zip(panels,('Original','992','Original / 992 50%'))):
                xx=8+i*294;yy=28+index*211
                d.text((xx,yy),key+' '+title,font=font,fill='#232323')
                z.paste(pic,(xx,yy+22))
    z.save(dest/'TRAYECTORIAS_992.jpg',quality=84)
if __name__=='__main__':run(*sys.argv[1:])
