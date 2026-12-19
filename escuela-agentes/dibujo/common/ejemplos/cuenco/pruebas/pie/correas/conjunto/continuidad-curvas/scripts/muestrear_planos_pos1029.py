"""Measure donor lanes entirely on their own side of the known boundary."""
import csv
import sys
import numpy as np
from PIL import Image
from lote_planos_1015 import lum, registered

OFFSETS={'near_leather':range(-5,-1),'far_leather':range(-10,-6),
         'near_skin':range(2,6),'far_skin':range(7,11)}
def main(original, retained, support, output):
    images=[('original','target',lum(registered(original))),
            ('992','old',lum(np.asarray(Image.open(retained).convert("RGB"),float)))]
    with open(support,newline='') as source, open(output,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(['id','station','image','lane','edge','n','median','p10','p90'])
        for row in csv.DictReader(source):
            n=int(row['station'])
            for name,edge_key,im in images:
                edge=float(row[edge_key])
                ei=int(np.ceil(edge))
                for lane,offsets in OFFSETS.items():
                    pos=ei+np.array(list(offsets))
                    if row['id']=='A1':
                        v=im[pos-175,n-877:n-874]
                    else:
                        v=im[n-176:n-173,pos-876]
                    p10,mid,p90=np.quantile(v,[.1,.5,.9])
                    writer.writerow([row['id'],n,name,lane,edge,v.size,round(float(mid),2),
                                     round(float(p10),2),round(float(p90),2)])
if __name__ == '__main__':
    main(*sys.argv[1:])
