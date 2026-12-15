"""Reproducible, abstaining edge measurement on registered CLEAN images."""
import argparse
import csv
import runpy
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter1d,map_coordinates
from scipy.signal import find_peaks
from scipy.special import erf

STEP=.25
X=np.arange(-55,55+STEP,STEP)
LUMA=np.array([.213,.715,.072])
# Broad search windows only; offsets are never returned as measurements.
WINDOWS={
 'A':[((-29,-7),None),((-36,-9),(13,38)),((-38,-10),(10,39)),((-39,-12),None),((-40,-10),None)],
 'B':[((-26,-10),(9,28)),((-29,-12),(8,25)),((-31,-12),None),((-34,-13),None),((-35,-14),None)],
 'C':[((-21,-4),(3,20)),((-20,-2),(5,23)),((-21,-3),(6,25)),((-16,2),None),((-16,1),None)],
 'D':[(None,(-2,22)),(None,(-2,23)),((-16,0),(-2,23)),((-16,0),(-1,21)),(None,(0,22))]}

def sample(image, station, offsets, transform=None):
    cx,cy,dx,dy=station;n=np.hypot(dx,dy);dx,dy=dx/n,dy/n
    x=cx+X[None,:]*dx-np.asarray(offsets)[:,None]*dy
    y=cy+X[None,:]*dy+np.asarray(offsets)[:,None]*dx
    if transform is None:
        coords=(y-175,x-876)
    else:
        xx,yy=x-876,y-175
        coords=(237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy)
    return sum(k*map_coordinates(image[...,i],coords,order=1,mode='nearest') for i,k in enumerate(LUMA))

def edge_1d(profile, bounds, sign, sigma):
    g=sign*gaussian_filter1d(profile,sigma/STEP,order=1)/STEP
    idx,_=find_peaks(g,distance=int(2.0/STEP))
    lo,hi=bounds
    idx=[j for j in idx if lo+.65 < X[j] < hi-.65 and g[j]>=3.0]
    if not idx:return None
    idx.sort(key=lambda i:g[i],reverse=True)
    j=idx[0]
    if len(idx)>1 and g[idx[1]]>.79*g[j] and abs(X[idx[1]]-X[j])>2.0:return None
    u,v,w=g[j-1:j+2]
    off=0 if u-2*v+w>=0 else .5*(u-w)/(u-2*v+w)
    t=X[j]+STEP*np.clip(off,-.5,.5)
    y0=np.median(profile[(X>=t-5)&(X<=t-2.8)])
    y1=np.median(profile[(X>=t+2.8)&(X<=t+5)])
    if sign*(y1-y0)<9:return None
    return float(t)

def detect(profiles,bounds,sign):
    if bounds is None:return None,'occluded or ambiguous by protocol'
    fits=[]
    for p in profiles:
        a,b=[edge_1d(p,bounds,sign,s) for s in (.75,1.15)]
        if a is not None and b is not None and abs(a-b)<=1.0:fits.append((a+b)/2)
    if len(fits)<3:return None,'weak or competing transition'
    uncertainty=(max(fits)-min(fits))/2
    if uncertainty>1.8:return None,'inconsistent across neighbor lines'
    return (float(np.median(fits)),float(max(.65,uncertainty))),'candidate'

def synthetic():
    rng=np.random.default_rng(42)
    err=[]
    for phase in np.linspace(0.06,.94,9):
        known=[-13+phase,11.4+phase]
        profiles=[]
        for _ in range(5):
            p=178-65*.5*(1+erf((X-known[0])/1.5))+65*.5*(1+erf((X-known[1])/1.6))
            profiles.append(p+rng.normal(0,.60,len(X)))
        for t,bound,sign in zip(known,[(-21,-6),(5,20)],[-1,+1]):
            e,_=detect(profiles,bound,sign)
            assert e is not None
            err.append(abs(t-e[0]))
    assert max(err)<.35,max(err)
    assert detect(np.full((5,len(X)),140.0),(-20,-2),-1)[0] is None
    assert detect(np.full((5,len(X)),140.0),None,-1)[0] is None
    print(f'Synthetic: {len(err)} known edges, max error {max(err):.3f} px; flat and occluded controls abstain')

def run(ref,base,candidate,layout,out):
    normal=runpy.run_path(str(layout))['NORMALS']
    datasets={'reference':(ref,True),'980':(base,None),'981':(candidate,None)}
    fields=['strap','station','image','left_px','right_px','width_px','center_px',
            'width_over_crop_span','center_over_crop_span','left_local_floor_px','right_local_floor_px','left_reason','right_reason']
    fixed_span=base.shape[1]-1 # invariant registered chart span; not a measured foot length
    with open(out,'w',newline='') as f:
        rows=csv.DictWriter(f,fields);rows.writeheader()
        for strap,stations in normal.items():
            for i,st in enumerate(stations):
                for name,(im,trans) in datasets.items():
                    profiles=sample(im,st,[-2,-1,0,1,2],trans)
                    left,a=detect(profiles,WINDOWS[strap][i][0],-1)
                    right,b=detect(profiles,WINDOWS[strap][i][1],1)
                    width=right[0]-left[0] if left and right else None
                    center=(right[0]+left[0])/2 if width is not None else None
                    def fmt(x,n=1):return '' if x is None else round(x,n)
                    rows.writerow(dict(zip(fields,[strap,i+1,name,fmt(left and left[0]),fmt(right and right[0]),
                        fmt(width),fmt(center),fmt(width/fixed_span if width is not None else None,4),
                        fmt(center/fixed_span if center is not None else None,4),fmt(left and left[1]),
                        fmt(right and right[1]),a,b])))
    relation_out=Path(out).with_name(Path(out).stem+"_relaciones.csv")
    with relation_out.open("w",newline="") as f:
        fieldnames=["image","station","near_edge","far_edge","gap_px","strap_width_px","width_over_gap","status"]
        rows=csv.DictWriter(f,fieldnames);rows.writeheader()
        for name,(im,trans) in datasets.items():
            profiles=sample(im,normal["D"][3],[-2,-1,0,1,2],trans)
            near,a=detect(profiles,(-52,-33),+1) # outer edge of hanging cord
            far,b=detect(profiles,WINDOWS["D"][3][0],-1) # inner edge of D
            end,c=detect(profiles,WINDOWS["D"][3][1],+1)
            gap=far[0]-near[0] if near and far else None
            width=end[0]-far[0] if end and far else None
            rows.writerow(dict(zip(fieldnames,[name,"D4 horizontal","C hanging cord: right","D strap: inner",
                None if gap is None else round(gap,1),None if width is None else round(width,1),
                None if gap is None or width is None else round(width/gap,3),a+"; "+b+"; "+c])))

    cross_out=Path(out).with_name(Path(out).stem+"_proporciones.csv")
    with cross_out.open("w",newline="") as f:
        rows=csv.writer(f)
        rows.writerow(["image","landmarks","center_distance_px","B2_width_over_distance","D4_width_over_distance"])
        for name,(im,trans) in datasets.items():
            centers=[]; widths=[]
            for strap,i in (("B",1),("D",3)):
                st=normal[strap][i]
                profiles=sample(im,st,[-2,-1,0,1,2],trans)
                left,_=detect(profiles,WINDOWS[strap][i][0],-1)
                right,_=detect(profiles,WINDOWS[strap][i][1],1)
                if left is None or right is None:break
                u=np.asarray(st[2:],float);u/=np.linalg.norm(u)
                centers.append(np.asarray(st[:2])+u*(left[0]+right[0])/2)
                widths.append(right[0]-left[0])
            if len(centers)!=2:
                rows.writerow([name,"B2 center to D4 center","","",""]);continue
            dist=float(np.linalg.norm(centers[0]-centers[1]))
            rows.writerow([name,"B2 center to D4 center",round(dist,1),round(widths[0]/dist,4),round(widths[1]/dist,4)])

def main():
    p=argparse.ArgumentParser()
    for arg in ('reference','base','candidate','layout','out'):p.add_argument(arg,nargs='?',type=Path)
    p.add_argument('--self-test',action='store_true'); a=p.parse_args()
    if a.self_test:synthetic()
    if a.reference:
        load=lambda z:np.asarray(Image.open(z).convert('RGB'),float)
        run(load(a.reference),load(a.base),load(a.candidate),a.layout,a.out)
if __name__=='__main__':main()
