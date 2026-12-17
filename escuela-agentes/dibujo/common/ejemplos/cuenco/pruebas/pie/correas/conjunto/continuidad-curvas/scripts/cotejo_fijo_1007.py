"""Fixed values using the registered original and unchanged crop coordinates."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_perfiles_1001 import read_ref
def main(original,base,control,study,out):
    inputs=(('original',read_ref(original)),('999',Image.open(base)),('1006',Image.open(control)),('1007',Image.open(study)))
    with open(out,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(('image','id','metric','value'))
        for name,im in inputs:
            a=gaussian_filter(np.asarray(im.convert('L'),dtype=float),1)
            gy,gx=np.gradient(a)
            def f(x,y):return float(a[y-175,x-876])
            rows=[('A2','crest slope x1045/y243',gy[243-175,1045-876]),
                  ('A3','skin-to-leather slope x1064/y347',gx[347-175,1064-876]),
                  ('B1','entry face-to-shadow x1123/y306→312',f(1123,306)-f(1123,312)),
                  ('C3','cord front-to-shadow y247/x1231→1235',f(1231,247)-f(1235,247))]
            for y in (215,217,219,223,227,229):
                rows.append(('C4',f'outer peak at y{y}',1264+int(np.argmax(gx[y-175,1264-876:1292-876]))))
            for k,metric,value in rows:writer.writerow((name,k,metric,round(float(value),3)))
if __name__=='__main__':main(*sys.argv[1:])
