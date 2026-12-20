"""Cross-section pairs selected on visible intervals, not a width estimator."""
import csv
import sys
import numpy as np
from PIL import Image,ImageDraw
from lote_planos_1015 import lum,registered,asim
from anclas_reconstruccion_pos1036 import derivative

# Fixed windows chosen separately for the negative and positive signals.
ZONES={
 'A3': ('y', (337,340,343,346,349,352), (1054,1066), (1064,1074), (1049,330,1081,360)),
 'A5': ('y', (365,367,369,371,373,375), (1121,1138), (1123,1144), (1117,361,1148,378)),
 'B3': ('x', (1152,1154,1156,1158,1160,1162), (334,352), (326,342), (1147,319,1169,355)),
 'B4': ('x', (1205,1207,1209,1211,1213,1215), (350,357), (344,350), (1201,340,1222,368)),
 'D1': ('y', (243,245,247,249,251,253), (1266,1274), (1271,1284), (1263,238,1290,259)),
}
def run(original,retained,prefix):
    frames=(registered(original),np.asarray(Image.open(retained).convert('RGB'),float))
    images=list(map(lum,frames))
    out=Image.new('RGB',(960,2*201),'#efe7dc'); d=ImageDraw.Draw(out)
    with open(prefix+'.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['id','axis','station','source','sigma','fall_coord','fall_value','rise_coord','rise_value','fall_internal_ge3','rise_internal_ge3'])
        for k,(key,(axis,stations,neg,pos,box)) in enumerate(ZONES.items()):
            for p in stations:
                for i,a in enumerate(images):
                    for sigma in (.8,1.4):
                        row=[]; flags=[]
                        for (lo,hi),sign in [(neg,-1),(pos,1)]:
                            v=derivative(a,axis,p,lo,hi,sigma)
                            n=np.argmax(sign*v)
                            row += [lo+n+.5,f'{v[n]:.3f}']
                            flags.append(int(0<n<hi-lo and sign*v[n]>=3))
                        w.writerow([key,axis,p,('original','992')[i],sigma,*row,*flags])
            x,y=k%3*320,k//3*201
            d.text((x+4,y+4),key,fill='#221c17')
            l,t,r,b=box
            for i,fr in enumerate(frames):
                crop=asim(fr).crop((l-876,t-175,r-876,b-175))
                scale=min(144/crop.width,140/crop.height)
                crop=crop.resize((int(crop.width*scale),int(crop.height*scale)),Image.Resampling.NEAREST)
                d.text((x+i*155+4,y+24),('REF','992')[i],fill='#221c17')
                out.paste(crop,(x+i*155+4,y+43))
    out.save(prefix+'.jpg',quality=90,optimize=True)
if __name__=='__main__': run(*sys.argv[1:])
