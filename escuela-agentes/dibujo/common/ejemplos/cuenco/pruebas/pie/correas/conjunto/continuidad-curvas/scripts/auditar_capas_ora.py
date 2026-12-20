"""Read existing ORA layer ownership and compare flattened crop coordinates."""
import csv,sys
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as E
from PIL import Image
import numpy as np

def run(retained,out,*files):
    keep=np.array(Image.open(retained).convert('RGB')).astype(float)
    spots=[('C2',1236,251),('D4_upper',1240,341),('D4_contact',1240,348),
           ('D4_distal',1240,356),('D4_right',1265,339),('D5',1261,248)]
    with open(out,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['ora','layer','name','x','y','alpha','mae_vs_992','fraction_rgb_exact'])
        for path in files:
            with ZipFile(path) as z:
                layers=E.fromstring(z.read('stack.xml')).iter('layer')
                m=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB').crop((876,175,1310,434))
                m=np.array(m).astype(float); delta=abs(m-keep)
                w.writerow([Path(path).name,'mergedimage.png','flattened','','','',round(float(delta.mean()),3),round(float((delta==0).all(axis=2).mean()),5)])
                for l in layers:
                    n,s=l.get('name'),l.get('src'); im=Image.open(BytesIO(z.read(s))).convert('RGBA')
                    a=np.array(im)[...,3];ox,oy=int(l.get('x','0')),int(l.get('y','0'))
                    for k,x,y in spots:
                        xx,yy=x-ox,y-oy; alpha=int(a[yy,xx]) if 0<=xx<a.shape[1] and 0<=yy<a.shape[0] else 0
                        if alpha or n in ('Pie y sandalia','Contacto de la suela','Sombra difusa del pie','Manta'):
                            w.writerow([Path(path).name,n,k,x,y,alpha,'',''])
if __name__=='__main__':run(*sys.argv[1:])
