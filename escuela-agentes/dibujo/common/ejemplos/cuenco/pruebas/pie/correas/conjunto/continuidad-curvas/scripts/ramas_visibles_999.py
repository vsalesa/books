"""Diagnostic branch probes, not a render: python ramas_visibles_999.py ORIGINAL 999 OUT."""
import sys,csv
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates, gaussian_filter1d
from scipy.signal import find_peaks
# Broad corridors set from registered side-by-side crops. Spatially separated role
# hypotheses are never merged into one winning peak.
SPECS={
 'A1-lip':('y',[925,930,935,940,945,950],1,[(322,333),(317,332),(314,326),(312,323),(311,319),(309,317)]),
 'A1-back':('y',[925,930,935,940,945,950],-1,[(308,325),(304,326),(301,322),(298,318),(297,315),(295,311)]),
 'A5-toe':('y',[1050,1054,1058,1062,1066,1070],-1,[(377,390)]*6),
 'A5-bed':('y',[1050,1054,1058,1062,1066,1070],1,[(391,402)]*6),
 'B4-seat':('y',[1178,1183,1188,1193,1198],1,[(349,360),(347,360),(347,359),(345,358),(343,357)]),
 'B4-rim':('y',[1178,1183,1188,1193,1198],-1,[(359,367),(357,367),(356,366),(355,365),(354,365)]),
 'C3-front-in':('x',[228,232,236,240,244],1,[(1232,1240),(1229,1236),(1228,1237),(1227,1235),(1226,1236)]),
 'C3-front-out':('x',[228,232,236,240,244],-1,[(1237,1243),(1234,1240),(1233,1239),(1231,1238),(1231,1238)]),
 'C3-return-in':('x',[228,232,236,240,244],1,[(1240,1250),(1239,1247),(1236,1245),(1235,1242),(1236,1245)]),
 'D4-bed':('y',[1259,1264,1269,1274,1279],1,[(326,335),(325,334),(326,333),(325,332),(320,331)]),
 'D4-outer':('y',[1259,1264,1269,1274,1279],1,[(340,349),(338,348),(335,345),(334,345),(331,342)]),
 'D5-dark':('x',[258,262,266,270,274,278,282],-1,[(1258,1274)]*5+[(1266,1278)]*2),
}
def detect(profile,start,bounds,sign):
    peaks=[]
    for sigma in (.75,1.15,1.55):
        g=np.gradient(gaussian_filter1d(profile,sigma))*sign
        options=sorted((int(i) for i in find_peaks(g)[0] if bounds[0]<=start+i<=bounds[1] and g[i]>=4.25),key=lambda i:-g[i])
        if not options:return None,'weak'
        if len(options)>1 and g[options[1]]>=.8*g[options[0]]:return None,'rival'
        peaks.append((options[0]+start,float(g[options[0]])))
    q=[x for x,_ in peaks]
    if max(q)-min(q)>2:return None,'unstable'
    return (peaks[1][0],round(peaks[1][1],2)),'ok'
def run(ref,study,dest):
    d=Path(dest);d.mkdir(exist_ok=True,parents=True)
    b=Image.open(study).convert('RGB');assert b.size==(434,259)
    y,x=np.indices((259,434),dtype=float)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
    inputs=[np.asarray(z.convert('L'),dtype=float) for z in (o,b)]
    records={}
    with (d/'ramas_visibles_999.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['branch','axis','station','lower','upper','sign','ref_peak','ref_grad','ref_status','study_peak','study_grad','study_status','delta_999_minus_ref'])
        for key,(axis,steps,sign,bounds) in SPECS.items():
            pts=[]
            for st,(l,h) in zip(steps,bounds):
                start=l-5
                values=[np.median(im[start-175:h+6-175,st-877:st-874],axis=1) if axis=='y' else np.median(im[st-176:st-173,start-876:h+6-876],axis=0) for im in inputs]
                (a,sa),(b_,sb)=[detect(v,start,(l,h),sign) for v in values]
                diff=b_[0]-a[0] if a and b_ else None
                wr.writerow([key,axis,st,l,h,sign,*(a or ('','')),sa,*(b_ or ('','')),sb,diff])
                pts.append((axis,st,a,b_,diff))
            records[key]=pts
            print(key,[(st,delta) for _,st,_,__,delta in pts if delta is not None])
    crops={'A1':(909,291,960,335),'A5':(1044,373,1080,406),'B4':(1173,336,1207,371),'C3':(1220,220,1252,250),'D4':(1253,315,1288,350),'D5':(1253,249,1283,288)}
    canvas=Image.new('RGB',(800,902),'#f4f0e9')
    g=ImageDraw.Draw(canvas);f=ImageFont.truetype('DejaVuSans.ttf',14)
    g.text((8,5),'Branch-restricted probe | teal / yellow: primary branch · pink / purple: other branch or reverse edge',font=f,fill='black')
    for idx,(code,box) in enumerate(crops.items()):
        l,t,r,bot=box
        for j,(im,lab) in enumerate(((o,'Original'),(b,'999'),(Image.blend(o,b,.5),'50% overlay'))):
            xx=8+j*265; yy=23+idx*146
            z=im.crop((l-876,t-175,r-876,bot-175)).resize(((r-l)*3,(bot-t)*3),Image.Resampling.NEAREST)
            q=ImageDraw.Draw(z)
            for k,rec in records.items():
                if not k.startswith(code):continue
                alt=k.split('-')[1] in ('back','toe','rim','return','outer')
                cols=('#fb76c2','#ba9df5') if alt else ('#28ecff','#ffdb51')
                for axis,st,a,b_,_ in rec:
                    for side,v in enumerate((a,b_)):
                        if not v or j not in (2,side):continue
                        x,y=(st,v[0]) if axis=='y' else (v[0],st)
                        x,y=(x-l)*3,(y-t)*3
                        q.ellipse((x-2,y-2,x+2,y+2),outline=cols[side])
            g.text((xx,yy),code+' · '+lab,font=f,fill='black')
            canvas.paste(z,(xx,yy+18))
    canvas.save(d/'RAMAS_VISIBLES_999.jpg',quality=78,optimize=True)
if __name__=='__main__':run(*sys.argv[1:])
