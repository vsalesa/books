"""Audit 1035 component provenance, without making a new candidate."""
import csv
import sys
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import binary_dilation
from lote_planos_1015 import lum,registered,asim
from lote_anclas_1035 import WINDOWS,ribbon,tangent,rope,support

def run(original,retained,donor,prefix):
    original=registered(original)
    keep=np.asarray(Image.open(retained).convert("RGB"),float)
    old=np.asarray(Image.open(donor).convert("RGB"),float)
    a,r=lum(keep),lum(original)
    fields={k:ribbon(a,r,k) for k in WINDOWS}
    fields.update(B1=tangent(a,'B1'),C1=tangent(a,'C1'),C2=rope(a),D4=support(a))
    fields={k:np.rint(v) for k,v in fields.items()}
    active=np.stack([v!=0 for v in fields.values()])
    assert active.sum(0).max()==1
    assert np.array_equal(old,np.clip(keep+sum(fields.values())[...,None],0,255))
    changed=(old!=keep).any(2)
    report=Image.new('RGB',(800,354),'#efe7dc'); d=ImageDraw.Draw(report)
    with open(prefix+'.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['id','pixels','x0','y0','x1_exclusive','y1_exclusive','other_within_2px'])
        for j,k in enumerate(('B1','B3')):
            m=(fields[k]!=0)&changed
            y,x=np.where(m)
            box=(int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1))
            l,t,r,b=box
            w.writerow([k,len(y),l+876,t+175,r+876,b+175,int((binary_dilation(m,iterations=2)&changed&~m).sum())])
            red=old.copy(); red[m]=[225,24,24]
            box2=(l-6,t-5,r+6,b+5)
            d.text((6,j*177+4),k+'   isolated change in red; clean panel is unmodified 1035',fill='#221c17')
            for i,(frame,title) in enumerate(zip((original,keep,old,red),('REF','992','1035','DIFF'))):
                d.text((i*200+5,j*177+23),title,fill='#221c17')
                crop=asim(frame).crop(box2)
                z=min(190/crop.width,128/crop.height)
                crop=crop.resize((int(crop.width*z),int(crop.height*z)),Image.Resampling.NEAREST)
                report.paste(crop,(i*200+5,j*177+42))
    report.save(prefix+'.jpg',quality=90,optimize=True)
if __name__=='__main__': run(*sys.argv[1:])
