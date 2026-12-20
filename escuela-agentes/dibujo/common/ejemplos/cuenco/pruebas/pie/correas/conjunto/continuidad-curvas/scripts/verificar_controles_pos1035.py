"""Non-regression controls for the retained 992 framing; never an acceptance score."""
import argparse,csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from lote_planos_1015 import X,Y,lum
from diagnostico_anclaje_pos1034 import cord

SHAPE=(259,434,3)
MASKS={
 'C4_neighbor_hold': (X>=1254)&(X<=1255)&(Y>=211)&(Y<=217),
 'C4_outer_hold': (X>=1267)&(Y>=207)&(Y<=224),
 'C2_lower_hold': (X>=1219)&(X<=1247)&(Y>=258)&(Y<=265),
 'D4_distal_hold': (X>=1235)&(X<=1249)&(Y>=351)&(Y<=363),
 'D5_shadow_hold': (X>=1264)&(X<=1272)&(Y>=255)&(Y<=286),
}
def load(path):
    v=np.asarray(Image.open(path).convert('RGB'))
    if v.shape!=SHAPE:raise ValueError(f'Expected the 992 framing {SHAPE}, got {v.shape} for {path}')
    return v

def bend(axes):
    # Compare average direction on the two adjacent 3-row spans, not single-pixel peaks.
    middle=axes.mean(axis=1)
    return np.max(np.abs(middle[6:]-2*middle[3:-3]+middle[:-6]))/3

def audit(base,versions):
    for name,p in versions:
        diff=(p!=base).any(axis=2)
        for k,m in MASKS.items():
            n=int((diff&m).sum())
            yield name,k,'blocked' if n else 'clear',n,'changed pixels'
        for s in (.6,1.,1.4):
            _,old=cord(lum(base),s);_,cur=cord(lum(p),s)
            # Classify large new turns; smaller visually apparent bows still require review.
            prev,now=bend(old),bend(cur)
            yield name,f'C2_turn_sigma_{s:g}','review' if now-prev>.34 else 'clear',round(float(now-prev),3),'bend increase, px per row'

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('retained');p.add_argument('csv');p.add_argument('trials',nargs='+')
    p.add_argument('--strict',action='store_true',help='Exit 2 if a fixed control is altered')
    args=p.parse_args()
    base=load(args.retained)
    rows=list(audit(base,[(Path(v).stem,load(v)) for v in args.trials]))
    with open(args.csv,'w',newline='') as f:
        w=csv.writer(f);w.writerow(['trial','control','result','value','measure']);w.writerows(rows)
    for name,ctrl,result,v,measure in rows:
        if result!='clear':print(f'{name} {result}: {ctrl} {v} ({measure})')
    return 2 if args.strict and any(x[2]=='blocked' for x in rows) else 0
if __name__=='__main__':sys.exit(main())
