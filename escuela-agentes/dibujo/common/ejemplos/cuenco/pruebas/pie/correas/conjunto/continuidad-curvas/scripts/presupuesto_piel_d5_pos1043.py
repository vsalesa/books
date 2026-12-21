"""Estimate a bounded D5 skin-only change from two independent tonal anchors."""
import argparse,csv
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d
from lote_planos_1015 import registered,lum

def run(a):
    im=[registered(a.original)]+[np.asarray(Image.open(v).convert('RGB'),float) for v in (a.retained,a.candidate)]
    assert all(v.shape==(259,434,3) for v in im)
    support=np.s_[255-175:287-175,1264-876:1273-876]
    assert np.array_equal(im[1][support],im[2][support]),'protected shadow differs'
    def strips(a):
        return np.stack([np.median(a[:,l-876:r+1-876],axis=1) for l,r in ((1252,1255),(1260,1263),(1264,1267))])
    L,C=[np.stack([strips(f(v)) for v in im]) for f in (lum,lambda v:v[:,:,0]-v[:,:,2])]
    with open(a.csv,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(('sigma','y','ref_skin_delta','ret_skin_delta','candidate_skin_delta',
                    'ref_shadow_delta','candidate_shadow_delta',
                    'add_from_skin','add_from_shadow','ref_rb_delta','candidate_rb_delta'))
        for s in (.8,1.4):
            q=gaussian_filter1d(L,s,axis=-1)
            c=gaussian_filter1d(C,s,axis=-1)
            ds=q[:,1]-q[:,0]
            dh=q[:,1]-q[:,2]
            dc=c[:,1]-c[:,0]
            for y in range(260,281):
                i=y-175
                w.writerow((s,y,*[round(float(v),3) for v in
                    (*ds[:,i],dh[0,i],dh[2,i],ds[0,i]-ds[2,i],dh[0,i]-dh[2,i],dc[0,i],dc[2,i])]))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('original','retained','candidate','csv'):
        p.add_argument(n)
    run(p.parse_args())
