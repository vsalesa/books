"""Diagnostic overlay: keep two-scale signed continuous tracks separate from painting."""
import csv
import sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered,asim
from anclas_reconstruccion_pos1036 import derivative

Y=np.arange(325,359)
L,R=1104,1131
P=np.arange(L,R+1)+.5

def follow(g):
    # Score the supporting positive slope; cap strong pixels and limit abrupt jumps.
    score=np.minimum(g,22).copy()
    offsets=np.abs(np.arange(len(P))[:,None]-np.arange(len(P)))
    transition=np.where(offsets<=3,2.4*offsets**1.5,np.inf)
    state=score[0].copy()
    links=[]
    for row in score[1:]:
        c=state[:,None]-transition
        links.append(np.argmax(c,axis=0))
        state=row+np.max(c,axis=0)
    idx=[np.argmax(state)]
    for link in reversed(links):idx.append(link[idx[-1]])
    return np.array(idx[::-1])

def run(original,retained,trial,prefix):
    inputs=[registered(original)]
    inputs.extend(np.asarray(Image.open(p).convert("RGB"),float) for p in (retained,trial))
    sheet=Image.new('RGB',(960,496),'#efe7dc'); d=ImageDraw.Draw(sheet)
    with open(prefix+'.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['frame','y','x08','x14','slope08','slope14','single_row_peak14','support'])
        for i,(name,frame) in enumerate(zip(('ref','992','1037'),inputs)):
            a=lum(frame)
            mats=[np.array([derivative(a,'y',y,L,R,s) for y in Y]) for s in (.8,1.4)]
            idx=[follow(v) for v in mats]
            scores=[g[np.arange(len(Y)),ind] for g,ind in zip(mats,idx)]
            internal=np.all((np.array(idx)>0)&(np.array(idx)<len(P)-1),axis=0)
            ok=(abs(idx[0]-idx[1])<=1)&internal&(scores[0]>=6)&(scores[1]>=5)
            x14=P[idx[1]]
            l,t,r,b=1098,321,1138,363
            for j in (0,1):
                crop=asim(frame[t-175:b-175,l-876:r-876]).resize(((r-l)*5,(b-t)*5),Image.Resampling.NEAREST)
                if j:
                    c=ImageDraw.Draw(crop)
                    for y,x,good in zip(Y,x14,ok):
                        c.ellipse(((x-l)*5-2,(y-t)*5-2,(x-l)*5+2,(y-t)*5+2),fill='#00d6cf' if good else '#ff9552')
                sheet.paste(crop,(i*320+55,28+234*j))
            d.text((i*320+55,8),name,fill='#221c17')
            d.text((i*320+55,250),'cyan: both scales; orange: unconfirmed',fill='#221c17')
            for j,y in enumerate(Y):
                out.writerow([name,y,P[idx[0][j]],P[idx[1][j]],*map(lambda g:f'{g[j]:.3f}',scores),
                              P[np.argmax(mats[1][j])],int(ok[j])])
    sheet.save(prefix+'.jpg',quality=90,optimize=True)
if __name__=='__main__':run(*sys.argv[1:])
