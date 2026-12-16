"""Constrained profile offsets on observed samples; no image IO.
python limitar_giros_999.py tangentes_1001.csv OUTPUT_DIRECTORY
"""
import csv,sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

SPANS={'A1':(921,949),'B4':(1187,1203),'C4':(198,219)}
BUDGET=8.
def basis(u):
    v=u*2-1
    w=64.*(u*(1-u))**3
    return w[:,None]*np.column_stack([np.ones_like(v),v,v*v,v**3])
def turns(z,i):
    a,b,c=z[i-4],z[i],z[i+4]
    return np.degrees(np.arctan((c-b)/4)-np.arctan((b-a)/4))
def solve(x,o,b,fitmask,indices):
    baseerr=np.abs(turns(b,indices)-turns(o,indices))
    grid=np.linspace(0,1,160); mat=basis(grid)
    dx2=np.diff(mat,n=2,axis=0)*(len(grid)-1)**2/((len(b)-1)**2)
    def score(p):
        d=(b+x@p-o)[fitmask]
        return np.mean(np.sqrt(d*d+.16))+.08*np.mean((dx2@p)**2)+.0001*np.sum(p*p)
    def constraints(p):
        diff=turns(b+x@p,indices)-turns(o,indices)
        return np.r_[BUDGET+baseerr-diff,BUDGET+baseerr+diff,6.-mat@p,6.+mat@p]
    r=minimize(score,np.zeros(x.shape[1]),method='SLSQP',constraints=[{'type':'ineq','fun':constraints}],options={'maxiter':250,'ftol':1e-10})
    return r.x if r.success and np.min(constraints(r.x))>=-1e-7 else None
def process(rows,lo,hi):
    by={int(r['station']):r for r in rows}
    s=np.arange(lo,hi+1)
    o,b,t=np.array([[float(by[k][label]) if by[k][label] else np.nan for k in s] for label in ('peak_ref','peak_999','peak_1001')])
    valid=np.isfinite(o)&np.isfinite(b)
    turn=np.array([i for i in range(4,len(s)-4) if valid[i-4:i+5].all()])
    if not valid[0] or not valid[-1] or len(turn)<5:raise ValueError('no anchored supported turn')
    x=basis((s-lo)/(hi-lo))
    co=solve(x,o,b,valid,turn)
    if co is None:raise ValueError('infeasible or unstable')
    full=x@co; held=np.full_like(full,np.nan)
    ang=[]
    for fold in range(5):
        reserve=np.arange(len(s))%5==fold
        # Held-out reference positions never participate in the angular constraints.
        qa=turn[~(reserve[turn-4]|reserve[turn]|reserve[turn+4])]
        # Three secant endpoints are in different residue classes. To test angular
        # transfer, evaluate all turns that touched any reserved endpoint.
        qb=turn[(reserve[turn-4]|reserve[turn]|reserve[turn+4])]
        coef=solve(x,o,b,valid&~reserve,qa)
        if coef is None:raise ValueError('holdout solve failed')
        pred=x@coef; held[reserve]=pred[reserve]
        ang.extend(abs(turns(b+pred,qb)-turns(o,qb))-abs(turns(b,qb)-turns(o,qb)))
    extra=np.full_like(full,np.nan)
    extra[turn]=abs(turns(b+full,turn)-turns(o,turn))-abs(turns(b,turn)-turns(o,turn))
    old=np.mean(abs((b-o)[valid])); new=np.mean(abs((b+held-o)[valid]))
    worst=float(np.nanmax(extra)); worst_held=float(max(ang))
    state='reserve' if (old-new>=.35 and worst_held<=12 and np.max(abs(full))>=.75) else 'hold'
    return s,o,b,t,full,held,extra,(state,int(sum(valid)),len(turn),old,new,worst,worst_held,np.max(abs(full)))
def run(src,dest):
    d=Path(dest);d.mkdir(exist_ok=True,parents=True)
    gh={}
    with open(src,newline='') as f:
        for r in csv.DictReader(f):gh.setdefault(r['id'],[]).append(r)
    fmt=lambda x:round(float(x),4) if np.isfinite(x) else ''
    with (d/'limitar_giros_999.csv').open('w',newline='') as f,(d/'resumen_giros_999.csv').open('w',newline='') as ff:
        w=csv.writer(f);w.writerow(['id','station','peak_ref','peak_999','peak_1001','proposed_delta','held_out_delta','extra_turn_deg'])
        ww=csv.writer(ff);ww.writerow(['id','state','valid_pairs','turns','base_mae_px','out_of_fold_mae_px','fit_max_extra_turn_deg','held_out_max_extra_turn_deg','max_delta_px'])
        for k,(lo,hi) in SPANS.items():
            *z,m=process(gh[k],lo,hi)
            for a in zip(*z):w.writerow([k,*map(fmt,a)])
            ww.writerow([k,m[0],*map(fmt,m[1:])]);print(k,*m)
if __name__=='__main__':run(*sys.argv[1:])
