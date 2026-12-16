"""One map-wide edge screen, never a material segmentation or a render.
python anclas_curvatura_999.py original.png SELECCION_999_ESTUDIO.png output
"""
import sys,csv
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import map_coordinates, gaussian_filter1d
from scipy.signal import find_peaks

# Signed transition along probe, 0 retains either sign but both images must agree.
# Endpoints define search windows only; markers are not asserted homologies.
MAP={
 'A1':('y',[(925,308),(954,292),(979,289)],10,1),
 'A2':('y',[(1019,249),(1047,249),(1076,266)],13,-1),
 'A3':('x',[(324,1059),(350,1064),(374,1064)],12,-1),
 'A4':('x',[(332,1114),(350,1118),(374,1114)],9,1),
 'A5':('y',[(1054,387),(1070,396),(1084,393)],10,0),
 'B1':('y',[(1108,302),(1124,309),(1134,311)],12,1),
 'B2':('y',[(1123,281),(1143,288),(1166,296)],10,-1),
 'B3':('y',[(1119,307),(1144,316),(1168,337)],10,1),
 'B4':('y',[(1172,354),(1194,349),(1212,343)],12,0),
 'C1':('y',[(1143,179),(1164,190),(1185,199)],8,-1),
 'C2':('y',[(1148,209),(1202,231),(1213,237)],10,1),
 'C3':('x',[(216,1237),(230,1237),(246,1227)],12,0),
 'C4':('x',[(192,1274),(204,1277),(218,1270)],10,1),
 'D1':('x',[(236,1274),(251,1280),(278,1292)],10,1),
 'D2':('x',[(280,1294),(294,1298),(314,1290)],10,1),
 'D3':('x',[(297,1275),(309,1274),(326,1264)],8,-1),
 'D4':('y',[(1250,335),(1270,331),(1288,325)],12,0),
 'D5':('x',[(259,1266),(269,1266),(281,1267)],10,0),
}
def scan(v, start, sign):
    peaks=[]
    for sig in (.8,1.15,1.55):
        dv=np.gradient(gaussian_filter1d(v,sig))
        g=dv*sign if sign else abs(dv)
        i=sorted((int(i) for i in find_peaks(g)[0] if 1<i<len(g)-2),key=lambda i:-g[i])
        if not i or g[i[0]]<4.5: return None,'weak'
        if len(i)>1 and g[i[1]]>=.77*g[i[0]]: return None,'competing'
        peaks.append((i[0]+start,int(np.sign(dv[i[0]]))))
    if max(p[0] for p in peaks)-min(p[0] for p in peaks)>2 or len(set(p[1] for p in peaks))!=1:
        return None,'unstable'
    return peaks[1],'peak'
def run(ref,study,out):
    d=Path(out);d.mkdir(exist_ok=True,parents=True)
    b=Image.open(study).convert('RGB');assert b.size==(434,259)
    y,x=np.indices((259,434),dtype=float)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
    planes=[np.asarray(z.convert('L'),dtype=float) for z in (o,b)]
    vis=[q.resize((868,518),Image.Resampling.NEAREST) for q in (o,b,Image.blend(o,b,.5))]
    grids=[ImageDraw.Draw(z) for z in vis]
    with (d/'anclas_curvatura_999.csv').open('w',newline='') as f:
        wr=csv.writer(f); wr.writerow(['id','axis','station','search_center','original_peak','original_sign','original_status','study_peak','study_sign','study_status','paired','delta_study_minus_ref'])
        for key,(axis,knots,r,sign) in MAP.items():
            n=0
            for st in range(knots[0][0],knots[-1][0]+1,3):
                c=round(np.interp(st,*zip(*knots))); l=max(876 if axis=='x' else 175,c-r); h=c+r+1
                out=[]
                for p in planes:
                    v=np.median(p[st-176:st-173,l-876:h-876],axis=0) if axis=='x' else np.median(p[l-175:h-175,st-877:st-874],axis=1)
                    out.append(scan(v,l,sign))
                (a,sa),(b_,sb)=out
                pair=bool(a and b_ and a[1]==b_[1]); n+=pair
                wr.writerow([key,axis,st,c,*(a or ('','')),sa,*(b_ or ('','')),sb,int(pair),b_[0]-a[0] if pair else ''])
                if not pair:continue
                for j,q in enumerate((a,b_)):
                    xp,yp=(q[0],st) if axis=='x' else (st,q[0]); xp,yp=2*(xp-876),2*(yp-175)
                    col=('#43eeff','#ffdb5b')[j]
                    for g in (grids[j],grids[2]):g.ellipse((xp-2,yp-2,xp+2,yp+2),outline=col,width=1)
            print(key,n)
    # Full registered view retained; local patches repeated only where a new hypothesis is under review.
    sheet=Image.new('RGB',(890,1690),'#f4f0e9')
    g=ImageDraw.Draw(sheet); ft=ImageFont.truetype('DejaVuSans.ttf',15)
    for i,(pic,title) in enumerate(zip(vis,('Original','999','Original + 999 (50%)'))):
        yy=16+i*555;g.text((11,yy),title+' | same-sign tonal peaks, not material edges',font=ft,fill='#232323');sheet.paste(pic,(11,yy+22))
    sheet.save(d/'ANCLAS_CURVATURA_999.jpg',quality=78,optimize=True)
if __name__=='__main__':run(*sys.argv[1:])
