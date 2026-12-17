"""Read-only audit of layer proposals. ORIGINAL 999 1006 OUT.csv."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from lote_mascaras_1006 import domains
from lote_perfiles_1001 import read_ref

# Inclusive, conservative sampling windows selected from the registered clean
# crops. Geometry and tone are separate; locations are not physical widths.
BOXES={
 'A2_cloth':(1035,1048,230,238),
 'A2_skin_control':(1080,1100,250,265),
 'A2_leather':(1072,1082,284,294),
 'A2_old_mixed':(1042,1063,260,271),
 'A3_skin':(1050,1055,341,353),
 'A3_trough':(1064,1066,341,353),
 'A3_leather':(1072,1077,341,353),
 'B1_face':(1122,1131,301,305),
 'B1_shadow':(1124,1130,312,315),
 'C3_front':(1232,1234,256,263),
 'C3_right_shade':(1237,1238,256,263),
 'C3_skin_control':(1242,1245,245,251),
}

def main(original,base,study,out):
    inputs=(('original',read_ref(original)),('999',Image.open(base)),('1006',Image.open(study)))
    with open(out,'w',newline='') as stream:
        writer=csv.writer(stream)
        writer.writerow(('image','kind','zone','coordinates','p10','p50','p90'))
        for label,im in inputs:
            assert im.size==(434,259)
            src=np.asarray(im.convert('L'),dtype=float)
            for k,(x,X,y,Y) in BOXES.items():
                lo,cen,hi=np.percentile(src[y-175:Y-174,x-876:X-875],(10,50,90))
                writer.writerow((label,'sample',k,f'x{x}:{X} y{y}:{Y}',*[round(v,2) for v in (lo,cen,hi)]))
        src=np.asarray(Image.open(base).convert('L'),dtype=float)
        reg=domains()
        for k,stations in (('A2',[(1045,246),(1050,247),(1055,247),(1060,247)]),
                           ('C3',[(1231,243),(1232,245),(1233,247),(1233,250)])):
            across,along,t,old,new,dist,w,depth,b=reg[k]
            if k=='C3':
                kernels=[(across<=old[...,0]-2)&(across>=old[...,0]-depth),
                         (across>=old[...,0]+1.2)&(across<=old[...,1]-1.2),
                         (across>=old[...,1]+1.8)&(across<=old[...,1]+depth)]
                names=('left','front','right')
            else:
                kernels=[(across<=old[...,0]-2)&(across>=old[...,0]-depth),
                         (across>=old[...,0]+2)&(across<=old[...,0]+depth)]
                names=('outside','leather')
            for n,good in zip(names,kernels):
                good=good&(along>=t[0,0]-2)&(along<=t[-1,0]+2)
                sigma=(5,5) if k=='A2' else (3.8,3.8)
                z=gaussian_filter(src*good,sigma,truncate=7)/np.maximum(gaussian_filter(good.astype(float),sigma,truncate=7),1e-13)
                for x,y in stations:
                    writer.writerow(('1006','donor estimate',k+'_'+n,f'x{x} y{y}','',round(z[y-175,x-876],2),''))
if __name__=='__main__':
    main(*sys.argv[1:])
