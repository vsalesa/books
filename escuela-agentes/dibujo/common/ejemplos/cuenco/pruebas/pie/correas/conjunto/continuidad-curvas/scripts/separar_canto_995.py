"""One study: retain A1/B2/B3 from 994, reconstruct C4 coverage without warping the knot.
Usage: python separar_canto_995.py ORIGINAL.png STUDY992.png STUDY994.png OUT
"""
import csv
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter1d,map_coordinates

def byte(a):
    return np.uint8(np.rint(np.clip(a,0,255)))

def run(ref,base,trial,dest):
    dest=Path(dest);dest.mkdir(parents=True,exist_ok=True)
    b=np.asarray(Image.open(base).convert('RGB'))
    q=np.asarray(Image.open(trial).convert('RGB'))
    assert b.shape==q.shape==(259,434,3)
    y,x=np.indices((259,434),dtype=float)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    xy=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],xy,order=1) for k in range(3)],-1))
    # C4 is disconnected spatially from A1/B2/B3 in 994.
    restore=(x+876>=1258)&(y+175>=190)&(y+175<=221)
    c=np.where(restore[...,None],b,q).copy()
    assert np.count_nonzero(np.any(b!=c,axis=-1))==700
    area=(x+876>=1259)&(y+175>=183)&(y+175<=219)
    # Previous verified x positions for visible silhouette against the light receiver.
    # Target a conservative shift; do not extend into the unresolved knot junction.
    anchors=np.array([184,190,200,202,204,206,208,210,212,214,216,218])
    residual=np.array([-2,-3,-3,-2,0,2,3,5,7,8,9,10])
    def basis(v):
        t=np.clip((np.asarray(v)-183)/37,0,1)
        env=(4*t*(1-t))**3
        return np.stack([env,env*(2*t-1),env*(2*t-1)**2],axis=-1)
    weights=np.where(anchors>=212,.21,1.)
    z=basis(anchors)
    k=np.linalg.solve((z*weights[:,None]).T@z+np.eye(3)*.035,(z*weights[:,None]).T@(residual*.58))
    lifts=basis(np.arange(183,221))@k
    assert np.max(np.abs(np.diff(lifts)))<.6
    assert lifts[0]==lifts[-1]==0
    gray=np.asarray(Image.fromarray(b).convert('L'),dtype=float)
    table=[]
    for row in range(184,220):
        yy=row-175
        # The silhouette is the steep edge against the light background, not the inner return.
        lo,hi=1263-876,1292-876
        filt=np.gradient(gaussian_filter1d(gray[yy],1.1))
        p=lo+int(np.argmax(filt[lo:hi]))
        if filt[p]<16 or p<lo+2:
            table.append((row,'skip_ambiguous',p+876,None,None))
            continue
        coords=np.arange(max(1259-876,p-8),min(434,p+9))
        # Estimate clean colors from each side of the measured silhouette;
        # use estimated coverage for the transition, not the gradient as a mask.
        leather=np.median(b[yy,p-5:p-2].astype(float),axis=0)
        background=np.median(b[yy,p+3:p+6].astype(float),axis=0)
        vector=leather-background
        if vector@vector<300:
            table.append((row,'skip_flat',p+876,None,None))
            continue
        rgb=b[yy,coords].astype(float)
        alpha=np.clip((rgb-background)@vector/(vector@vector),0,1)
        delta=lifts[row-183]
        new_alpha=np.interp(coords-delta,coords,alpha)
        taper=np.clip((7.5-np.abs(coords-p))/2,0,1)
        c[yy,coords]=byte(rgb+(new_alpha-alpha)[:,None]*vector*taper[:,None])
        gg=np.gradient(gaussian_filter1d(np.asarray(Image.fromarray(c[yy:yy+1]).convert('L'),dtype=float)[0],1.1))
        pnew=lo+int(np.argmax(gg[lo:hi]))
        table.append((row,'measured',p+876,pnew+876,round(float(delta),3)))
    assert np.array_equal(c[~area],np.where(restore[...,None],b,q)[~area])
    assert np.array_equal(c[100:,389:],b[100:,389:])
    with (dest/'canto_995.csv').open('w',newline='') as fp:
        wr=csv.writer(fp);wr.writerow(['y','status','study_992_x','study_995_x','alpha_displacement']);wr.writerows(table)
    out=Image.fromarray(c);out.save(dest/'CANTO_995_ESTUDIO.png')
    diff=np.any(c!=b,axis=-1)
    red=np.asarray(out.convert('L').convert('RGB')).copy();red[diff]=(231,34,46)
    ims=[o,Image.fromarray(b),Image.fromarray(q),out,Image.fromarray(red),Image.blend(o,out,.5)]
    for name,box,factor in [('PIE',(0,0,434,259),1),('C4',(365,6,412,60),4)]:
        w=(box[2]-box[0])*factor;h=(box[3]-box[1])*factor
        pane=Image.new('RGB',(3*w+32,2*(h+25)+8),'#f4f0e9')
        d=ImageDraw.Draw(pane);font=ImageFont.truetype('DejaVuSans.ttf',14)
        for i,(im,lab) in enumerate(zip(ims,('Original','992','994','995','Red vs 992','Original / 995 50%'))):
           xx=8+i%3*(w+8); yy=4+i//3*(h+25)
           d.text((xx,yy),name+' '+lab,fill='#232323',font=font)
           pane.paste(im.crop(box).resize((w,h),Image.Resampling.NEAREST),(xx,yy+22))
        pane.save(dest/f'CANTO_995_{name}.jpg',quality=84)
    print('Total vs 992:',diff.sum(),'; new C4 vs 992 within intended zone:',(diff&area).sum())
if __name__=='__main__': run(*sys.argv[1:])
