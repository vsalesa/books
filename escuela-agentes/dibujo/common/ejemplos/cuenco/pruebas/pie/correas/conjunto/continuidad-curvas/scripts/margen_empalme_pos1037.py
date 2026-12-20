"""Estimate room to join profile-only results along the visible material."""
import csv
import math
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import lum,registered
from perfil_anclado import collared_profile

# Longitudinal limits exclude the nearby join/shadow. Not a traced material mask.
PLANS={
 'A1':('x',(1018,1028),(1008,1040),(299.5,297.5),(293,307),2,1.35,1),
 'A4':('y',(337,346),(333,350),(1115.5,1120.5),(1106,1126),3,1.15,1),
 'C4':('y',(185,199),(181,201),(1262.5,1263),(1254,1267),2,1.05,-1),
 'D3':('y',(287,291),(286,294),(1276,1276.5),(1270,1283),2,1.25,-1),
}

def slices(a,axis,along,cross):
    if axis=='x':return a[np.ix_(cross-175,along-876)].T
    return a[np.ix_(along-175,cross-876)]

def run(original,retained,trial,out):
    reference=lum(registered(original))
    base,study=[lum(np.asarray(Image.open(p).convert("RGB"),float)) for p in (retained,trial)]
    with open(out,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['zone','end','station','limit','available_steps','delta_p95',
                    'ref_longitudinal_p90','992_longitudinal_p90','1037_longitudinal_p90',
                    'min_steps_at_reference_p90','cosine_steps_at_reference_p90','under_cosine_budget'])
        for key,(axis,ks,limits,centers,(l,r),c,width,sign) in PLANS.items():
            px=np.arange(l-3,r+4)
            for i,(k,limit,center) in enumerate(zip(ks,limits,centers)):
                p=np.median(slices(base,axis,np.arange(k-1,k+2),px),axis=0)
                modeled=collared_profile(px,p,l,r,center,collar=c,width=width,sign=sign)
                corridor=(px>l)&(px<r)
                d=np.float64(np.quantile(np.abs(modeled[corridor]-p[corridor]),.95))
                along=np.arange(min(k,limit),max(k,limit)+1)
                gradients=[]
                for a in (reference,base,study):
                    strip=slices(a,axis,along,px[corridor])
                    smooth=gaussian_filter1d(strip,.8,axis=0,mode='nearest')
                    gradients.append(float(np.quantile(np.abs(np.diff(smooth,axis=0)),.90)))
                cap=max(1.,gradients[0])
                # Mean-value lower bound, then smooth cosine estimate for fixed delta.
                min_steps=math.ceil(d/cap)
                cosine=math.ceil(math.pi*d/(2*cap))
                w.writerow([key,('start','end')[i],k,limit,abs(k-limit),f'{d:.3f}',
                            *[f'{g:.3f}' for g in gradients],min_steps,cosine,int(abs(k-limit)>=cosine)])
if __name__=='__main__':run(*sys.argv[1:])
