"""Audit where study edits touch hypothesized material; no new rendering."""
import csv,sys
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as E
from PIL import Image,ImageDraw
import numpy as np
from mapa_masas_992 import S

def run(base,ora,out,*trials):
    a=np.asarray(Image.open(base).convert('RGB'))
    with ZipFile(ora) as z:
        root=E.fromstring(z.read('stack.xml'))
        layer=next(i for i in root.iter('layer') if i.get('name')=='Pie y sandalia')
        assert (layer.get('x'),layer.get('y'))==('0','0')
        alpha=np.asarray(Image.open(BytesIO(z.read(layer.get('src')))).convert('RGBA'))[175:434,876:1310,3]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['trial','scope','mask','changed_pixels','total_in_scope'])
        for trial in trials:
            t=Path(trial).stem
            d=(np.asarray(Image.open(trial).convert('RGB'))!=a).any(axis=2)
            for key,((x,y,u,v),(_,people)) in S.items():
                usable=d[y-175:v-175,x-876:u-876]
                im=Image.new('L',(u-x,v-y));dr=ImageDraw.Draw(im)
                ids={k:j for j,k in enumerate('PLFRU',1)}
                for owner,poly in people:
                    dr.polygon([(px-x,py-y) for px,py in poly],fill=ids[owner])
                names={'P':'skin','L':'leather','F':'footbed','R':'rim','U':'uncertain'}
                for owner,idx in list(ids.items())+[('?',0)]:
                    w.writerow([t,key,names.get(owner,'unmapped'),int((usable&(np.asarray(im)==idx)).sum()),int(usable.sum())])
            y0,y1,x0,x1=329,363,1235,1265
            m=d[y0-175:y1-175,x0-876:x1-876]; b=alpha[y0-175:y1-175,x0-876:x1-876]
            for name,k in [('foot_opaque',b>=240),('foot_edge',(b>0)&(b<240)),('outside_foot',b==0)]:
                w.writerow([t,'D4_ORA_proxy',name,int((m&k).sum()),int(m.sum())])
if __name__=='__main__':run(*sys.argv[1:])
