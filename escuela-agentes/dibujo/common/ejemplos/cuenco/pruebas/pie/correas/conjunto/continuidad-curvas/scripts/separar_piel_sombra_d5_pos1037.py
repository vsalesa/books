"""Diagnostic strip ownership check; does not modify any image."""
import csv
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered,asim

WINDOWS=((1249,1254),(1255,1259),(1260,1263),(1264,1272))
HEIGHTS=tuple(range(252,281,2))

def run(original,retained,volume,rebuild,prefix):
    frames=[registered(original)]
    frames.extend(np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,volume,rebuild))
    a=list(map(lum,frames))
    # Confirm the relevant protected comparison before interpreting contrast.
    mask=np.s_[255-175:287-175,1264-876:1273-876]
    assert all(np.array_equal(frames[1][mask],fr[mask]) for fr in frames[2:])
    with open(prefix+'.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['frame','y','skin_anchor','skin_inner_minus_anchor','skin_near_minus_anchor','guard_minus_anchor',
                    'peak08','slope08','peak14','slope14','guarded_peak_both_scales'])
        for name,img in zip(('ref','992','1036','1037'),a):
            for y in HEIGHTS:
                v=np.median(img[y-176:y-173,1243-876:1281-876],axis=0)
                skin,near,approach,shadow=[np.median(v[l-1243:r+1-1243]) for l,r in WINDOWS]
                g=[np.diff(gaussian_filter1d(v,s))[1255-1243:1273-1243] for s in (.8,1.4)]
                pk=[int(np.argmin(z)) for z in g]
                peaks=[p+1255.5 for p in pk]
                support=all(1264<=x<=1272 for x in peaks) and abs(peaks[0]-peaks[1])<=1
                w.writerow([name,y,*[f'{z:.3f}' for z in (skin,near-skin,approach-skin,shadow-skin)],
                            peaks[0],f'{g[0][pk[0]]:.3f}',peaks[1],f'{g[1][pk[1]]:.3f}',int(support)])
    board=Image.new('RGB',(960,494),'#efe7dc'); d=ImageDraw.Draw(board)
    x,y=1240,245
    for i,(name,fr) in enumerate(zip(('ORIGINAL','992','1036','1037'),frames)):
        for j in (0,1):
            box=asim(fr[y-175:y-175+41,x-876:x-876+45]).resize((225,205),Image.Resampling.NEAREST)
            if j:
                c=ImageDraw.Draw(box)
                for pos,col in ((1255,'#00ddbb'),(1260,'#00ddbb'),(1264,'#ffb03f'),(1273,'#ffb03f')):
                    ix=(pos-x)*5;c.line((ix,30,ix,204),fill=col,width=1)
            board.paste(box,(i*240+6,25+j*231))
        d.text((i*240+7,7),name,fill='#221c17')
        d.text((i*240+7,240),'skin | guarded shadow',fill='#221c17')
    board.save(prefix+'.jpg',quality=90,optimize=True)
if __name__=='__main__':run(*sys.argv[1:])
