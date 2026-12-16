"""Plan matched-endpoint offsets from existing measurements; no image IO.
python empalmes_clavados_999.py tangentes_1001.csv OUTPUT_DIRECTORY
"""
from itertools import groupby
import csv,sys
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as P

# Station ranges are from the registered-seam check, not inferred hidden paths.
SPANS={'A1':(921,949),'A3':(326,357),'A4':(351,371),'B3':(1137,1153),'B4':(1187,1204),'C4':(198,222)}
# Limit to two shape terms. u^3(1-u)^3 forces zero value/tangent/curvature at endpoints.
CORE=P([0,0,0,1])*P([1,-1])**3*64
BASIS=(CORE,CORE*P([-1,2]))
def op(u,d=0):
    return np.column_stack([p.deriv(d)(u) for p in BASIS])
def fit(u,y,valid,L):
    X=op(u[valid])
    sm=op(np.linspace(0,1,100),2)/L**2
    W=X.T@X+16*(sm.T@sm)+.005*np.eye(2)
    return np.linalg.solve(W,X.T@y[valid])
def turns(z,i):
    a,b,c=z[i-4],z[i],z[i+4]
    return np.degrees(np.arctan((c-b)/4)-np.arctan((b-a)/4))
def runs_ok(mask):
    return all(len(list(group))<3 for flag,group in groupby(mask) if not flag)
def analyze(r,L0,L1):
    rr={int(q['station']):q for q in r}
    s=np.arange(L0,L1+1)
    get=lambda name:np.array([float(rr[x][name]) if rr[x][name] else np.nan for x in s])
    o,b,t=get('peak_ref'),get('peak_999'),get('peak_1001')
    valid=np.isfinite(o)&np.isfinite(b)
    if np.sum(valid)<12 or not (valid[0] and valid[-1]) or not runs_ok(valid):
        return s,o,b,t,valid,None,('insufficient contiguous evidence',)
    u=(s-L0)/(L1-L0); y=o-b;L=L1-L0
    q=fit(u,y,valid,L); dx=op(u)@q
    h=np.full_like(dx,np.nan)
    for k in range(3):
        part=(s-L0)%3==k
        h[part]=op(u[part])@fit(u,y,valid&~part,L)
    cv0=np.mean(abs(y[valid]));cv=np.mean(abs(y[valid]-h[valid]))
    err1001=abs(t-o)
    eligible=np.isfinite(err1001)&valid
    old_turn,new_turn=[],[]
    for i in range(4,len(s)-4):
        if not valid[i-4:i+5].all():continue
        origin=turns(o,i)
        old_turn.append(abs(turns(b,i)-origin))
        new_turn.append(abs(turns(b+dx,i)-origin))
    extra=max(np.asarray(new_turn)-old_turn,default=np.nan)
    assert np.max(abs(op(np.array([0.,1.]))@q))<1e-10
    for derivative in (1,2):assert np.max(abs(op(np.array([0.,1.]),derivative)@q))<1e-10
    delta=np.max(abs(dx))
    state=('retain geometric proposal' if cv0-cv>=.18 and np.isfinite(extra) and extra<12 and delta>=.5
           else 'hold: weak gain or angular evidence')
    return s,o,b,t,valid,(dx,h), (state,float(cv0),float(cv),len(old_turn),extra,float(delta),
        float(np.mean(err1001[eligible])) if np.any(eligible) else np.nan)
def main(src,out):
    d=Path(out);d.mkdir(parents=True,exist_ok=True)
    by={}
    with open(src,newline='') as f:
        for r in csv.DictReader(f):by.setdefault(r['id'],[]).append(r)
    with (d/'empalmes_clavados_999.csv').open('w',newline='') as f,(d/'resumen_empalmes_999.csv').open('w',newline='') as ff:
        w=csv.writer(f); w.writerow(['id','station','peak_ref','peak_999','peak_1001','proposed_delta','held_out_delta'])
        ww=csv.writer(ff);ww.writerow(['id','requested_lo','requested_hi','anchored_lo','anchored_hi','pairs','state','base_mae_px','out_of_fold_mae_px','common_turns','max_extra_turn_deg','max_delta_px','1001_mae_on_available_rows'])
        fmt=lambda v:round(float(v),3) if np.isfinite(v) else ''
        for k,(lo,hi) in SPANS.items():
            good=[int(z['station']) for z in by[k] if lo<=int(z['station'])<=hi and z['peak_ref'] and z['peak_999']]
            # Move a limit inward by up to three pixels to the nearest observed
            # station; do not extend beyond the declared span or cross a gap.
            start=good[0] if good and good[0]-lo<=3 else lo
            end=good[-1] if good and hi-good[-1]<=3 else hi
            s,o,b,t,v,ans,m=analyze(by[k],start,end)
            status=m[0];stats=[fmt(x) for x in m[1:]]
            ww.writerow([k,lo,hi,start,end,int(sum(v)),status,*stats]);print(k,int(sum(v)),status,stats)
            shifts=ans if ans else (np.full_like(o,np.nan),)*2
            for z in zip(s,o,b,t,*shifts):w.writerow([k,*map(fmt,z)])
if __name__=='__main__':main(*sys.argv[1:])
