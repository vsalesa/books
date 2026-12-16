"""Plan changes without painting. Reads paired tonal peaks, checks guard regions.
Usage: python preparar_lote_perfiles.py anclas_curvatura_999.csv original.png SELECCION_999_ESTUDIO.png SALIDA.csv
All coordinates are registered study space. Rectangles are planning envelopes, not masks.
"""
import csv
import sys
from PIL import Image
import numpy as np
from scipy.ndimage import map_coordinates

MIN_BATCH = 10
# Measured anchor stations; envelope x0,y0,x1,y1 (inclusive); max gap in stations.
# Envelopes include room for material donors but do not designate which pixels to copy.
ZONES = {
    'A3': ((330,336,345,351), (1044,325,1077,354), 9),
    'C4': ((201,204,207,210,213,216), (1260,197,1286,219), 3),
    'D1': ((260,263,266,269), (1279,259,1299,271), 3),
    'D3': ((306,309,312,315,318), (1264,303,1283,320), 3),
}
GUARDS = {
    'A3-tip': (1044,365,1080,402),
    'B2-middle': (1122,270,1167,303),
    'C2-middle': (1150,201,1205,243),
    'C3-knot': (1213,206,1251,252),
    'D1-loose-end': (1254,228,1293,257),
    'D5-smear': (1257,257,1274,283),
    'D2-lower-rim': (1286,289,1304,315),
    'D4-seat': (1248,323,1300,349),
}
# State is condition of the image supports, not an accepted correction.
HOLD = {
 'A1':'overlapping fold and material arc; no paired peak',
 'A2':'branch swaps across sign/position; pick visible curved arc first',
 'A4':'candidate branch at y350 interrupts the same visible face; separate receiver first',
 'A5':'three materials meet, but the paired peaks give no verified junction',
 'B1':'protect aligned lower run; material occlusion unresolved',
 'B2':'protect middle bend; no new width or position change supported',
 'B3':'only two distal stations; avoid extrapolating across missing interval',
 'B4':'no two verified boundaries of receiving plane; do not repeat value test',
 'C1':'center stable, endpoints disagree; avoid propagating shift',
 'C2':'protect 16 stations within one pixel',
 'C3':'knot branches not homologous; no continuation beneath loop',
 'D2':'protect lower outer curve; no new stable upper anchor',
 'D4':'footbed versus rim still unresolved; no receiver-value retest',
 'D5':'one paired peak is not a smear mask; protect attached contact shadow',
}
def intersects(a,b):
    return not (a[2]<b[0] or b[2]<a[0] or a[3]<b[1] or b[3]<a[1])
def registered_planes(ref,study):
    raw=np.asarray(Image.open(ref).convert('RGB'))
    b=Image.open(study).convert('L')
    assert b.size==(434,259)
    y,x=np.indices((259,434),dtype=float)
    m=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
    o=Image.fromarray(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1))
    return np.asarray(o.convert('L'),dtype=float),np.asarray(b,dtype=float)

def side_check(img,x,y):
    # 3 rows by 5 columns on each side, x−9..−5 and x+5..+9.
    y-=175; x-=876
    left,right=img[y-1:y+2,x-9:x-4],img[y-1:y+2,x+5:x+10]
    return int(np.median(right)-np.median(left)),int(max(np.ptp(left),np.ptp(right)))

def run(src,ref,study,dst):
    orig,base=registered_planes(ref,study)
    with open(src,newline='') as f: rows=list(csv.DictReader(f))
    assert {r['id'] for r in rows}==ZONES.keys()|HOLD.keys()
    lookup={(r['id'],int(r['station'])):r for r in rows}
    states={}
    for key,(stations, box, gap) in ZONES.items():
        anchors=[lookup[key,s] for s in stations]
        intact=all(r['paired']=='1' for r in anchors)
        collision=[k for k,b in GUARDS.items() if intersects(box,b)]
        collision.extend(k for k,(_,b,_) in ZONES.items() if k!=key and intersects(box,b))
        samples=[]
        contrast=[]
        ranges=[]
        if intact:
            for r in anchors:
                s=int(r['station'])
                a,b=int(r['original_peak']),int(r['study_peak'])
                for p in (a,b):
                    x,y=(p,s) if r['axis']=='x' else (s,p)
                    intact &= box[0]<=x<=box[2] and box[1]<=y<=box[3]
                samples.append(f'{s}:{a-b:+d}')
                assert r['axis']=='x'
                co,ro=side_check(orig,a,s)
                cb,rb=side_check(base,b,s)
                contrast.append((abs(co),abs(cb)))
                ranges.append((ro,rb))
                intact &= co*int(r['original_sign'])>=10 and cb*int(r['study_sign'])>=10
        if intact and not collision and max(b-a for a,b in zip(stations,stations[1:]))<=gap:
            state='bounded proposal'
            reason='Anchors exist and envelopes do not intersect; inspect material coverage before paint.'
        else:
            state='hold'; reason='No usable anchor set or collision: '+','.join(collision)
        low='/'.join(str(min(t)) for t in zip(*contrast))
        high='/'.join(str(max(t)) for t in zip(*ranges))
        states[key]=(state,':'.join(map(str,box)),';'.join(samples),low,high,reason)
    for k,v in HOLD.items(): states[k]=('hold','','','','',v)
    eligible=sum(x[0]=='bounded proposal' for x in states.values())
    with open(dst,'w',newline='') as f:
        wr=csv.writer(f)
        wr.writerow(['id','status','planning_envelope','station_to_reference_minus_999_px','min_edge_polarity_L_orig_study','max_side_range_L_orig_study','criterion'])
        for key in sorted(states):wr.writerow([key,*states[key]])
    # Eligibility is an upper bound: a geometric proposal still needs material coverage checked.
    print(f'{eligible}/{MIN_BATCH} bounded geometric proposals; '+('material validation required' if eligible>=MIN_BATCH else 'NO RENDER'))
if __name__=='__main__':run(*sys.argv[1:])
