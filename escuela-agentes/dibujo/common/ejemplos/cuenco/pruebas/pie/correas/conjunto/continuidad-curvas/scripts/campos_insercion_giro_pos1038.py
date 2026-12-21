"""Numerical sections for A2 insertion and D3 inner turn; no image output."""
import csv
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from campo_relieve_acotado import solve_profile
from lote_planos_1015 import lum, registered

PLANS={
    # along view, transverse view, active rows, plus and minus flank after sign
    "A2":((298,310),(1097,1114),(300,307),(1102,1105),(1106,1109),1111,1),
    "D3":((284,298),(1268,1285),(287,294),(1274,1278),(1279,1281),1282,-1),
}

def field(zone,r,b):
    along,normal,active,up,down,stop,sign=PLANS[zone]
    x=np.arange(*normal); y=np.arange(*along)
    def inside(t,bounds):
        return (t>=bounds[0])&(t<bounds[1])
    rows=inside(y,active)
    rise,fall=inside(x[:-1],up),inside(x[:-1],down)
    delta,cap=solve_profile(sign*r,sign*b,x,y,rows,fall,rise,stop,
                            inside(x,(up[0],stop)),inside(y[:-1],(active[0]-1,active[1])))
    return sign*delta,(x,y,rows,rise,fall),cap

def run(original,retained,previous,report):
    R=registered(original)
    B=np.asarray(Image.open(retained).convert("RGB"),float)
    P=lum(np.asarray(Image.open(previous).convert("RGB"),float))
    with open(report,"w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(("id","sigma","rows","first_flank_base_rmse","first_flank_candidate_rmse","first_flank_1037_rmse",
                    "second_flank_base_rmse","second_flank_candidate_rmse","second_flank_1037_rmse","full_pair_count_base",
                    "full_pair_count_model","full_pair_count_1037","count_rows","field_cap"))
        for zone,(along,normal,_,_,_,stop,sign) in PLANS.items():
            window=np.ix_(np.arange(*along)-175,np.arange(*normal)-876)
            rgb=B[window].transpose(1,0,2)
            r,b=lum(R[window]).T,lum(rgb)
            d,(x,y,rows,rise,fall),cap=field(zone,r,b)
            assert not field(zone,b,b)[0].any()
            assert not d[x>=stop].any() and not d[:,~rows].any()
            assert (rgb+d[:,:,None]).min()>=0 and (rgb+d[:,:,None]).max()<=255
            p=lum(np.rint(rgb+d[:,:,None]))
            for s in (.65,.8,1.4,1.65):
                rr,bb,pp,old=[np.diff(gaussian_filter(v,s),axis=0)*sign for v in (r,b,p,P[window].T)]
                def peak_pair(v):
                    u=v[rise]; z=-v[fall]
                    return (x[:-1][rise][u.argmax(axis=0)],x[:-1][fall][z.argmax(axis=0)],
                            u.max(axis=0)>0,z.max(axis=0)>0)
                rt,ft,ru,fd=peak_pair(rr)
                def count(v,yy):
                    a,z,u,dn=peak_pair(v)
                    return int(np.count_nonzero(yy&ru&fd&u&dn&(abs(a-rt)<=1)&(abs(z-ft)<=1)))
                for group,yy in (("train",rows&(y%2==0)),("held",rows&(y%2!=0)),("seams",~rows)):
                    values=[np.mean((v-rr)[np.ix_(m,yy)]**2)**.5 for m in (rise,fall) for v in (bb,pp,old)]
                    w.writerow((zone,s,group,*np.round(values,4),count(bb,yy),count(pp,yy),count(old,yy),sum(yy),round(cap,4)))
if __name__=="__main__":
    run(*sys.argv[1:])
