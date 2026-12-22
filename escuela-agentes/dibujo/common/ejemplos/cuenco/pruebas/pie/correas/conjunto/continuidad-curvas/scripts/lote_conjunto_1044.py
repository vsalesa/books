"""One combined output from retained 992. Reference pixels are only used in sheets."""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
from lote_planos_1015 import registered,asim,ease,pchip,X,Y
from lote_siluetas_1017 import sheet
from verificar_controles_pos1035 import MASKS,audit

SHAPE=(259,434,3)
CASES=('A2','A3','A4','B3','B4','C1','C3','C4','D2','D4','D5')
GEOM={'A4','D2'}
GUARDS={**MASKS,
 'A4_lower_join':(X>=1104)&(X<=1129)&(Y>=346)&(Y<=353),
 'C4_outer_top':(X>=1267)&(Y>=180)&(Y<=204),
 'A5_support':(X>=1142)&(X<=1149)&(Y>=373)&(Y<=377),
 'D4_actual_contact':(X>=1235)&(X<=1255)&(Y>=347)&(Y<=363),
 'D5_cord':(X>=1242)&(X<=1251)&(Y>=253)&(Y<=281),
 'B4_contact':(X>=1204)&(X<=1218)&(Y>=356)&(Y<=364),
}
def tap(a,lo,hi,soft):
    return ease((a-lo)/soft)*ease((hi-a)/soft)

def interp(knots,values,axis):
    return pchip(knots,values,axis)

def bump(d,radius):
    q=np.clip(np.abs(d)/radius,0,1)
    return (1-q*q)**2

def along_x(lo,hi,xx,yy,amplitude,rad,soft):
    return amplitude*tap(X,lo,hi,soft)*bump(Y-interp(xx,yy,X),rad)

def edge_transport(base,ys,centers,shifts,radius):
    center=interp(ys,centers,Y)
    delta=interp(ys,shifts,Y)*bump(X-center,radius)
    delta*=((Y>ys[0])&(Y<ys[-1]))
    assert np.min(np.diff(X-delta,axis=1))>.15, 'folded source grid'
    src=(Y-175,X-876-delta)
    warped=np.stack([map_coordinates(base[:,:,c],src,order=1,mode='nearest',prefilter=False) for c in range(3)],axis=-1)
    out=warped-base
    out[delta==0]=0
    return out

def fields(base):
    # Goals measured on original/992/1043; all amplitudes are bounded and
    # only source material from 992 is resampled. Identity elsewhere.
    a2=along_x(1120,1129,[1122,1126,1128],[308.7,309.0,309.2],-13,2.65,2.5)
    a3= -13*tap(Y,325,349,4)*bump(X-interp([328,335,342,346],[1060.3,1063,1064.5,1064.5],Y),3.7)
    a3*=X>=interp([328,335,342,346],[1057,1060,1061.5,1061.5],Y)
    a4=edge_transport(base,[314,321,325,330,335,339,345],
                      [1098.5,1101.5,1103.5,1106.5,1109.5,1111.5,1114.5],
                      [0,2.7,4.1,5.3,5.5,4.2,0],14.5)
    ex=interp([1130,1134,1138,1142,1146,1152],[317.5,319.5,320.5,323.5,325.5,329.5],X)
    b3= -17*tap(X,1129,1154,4)*bump(Y-(ex-5.3),4.4)
    b4=along_x(1205,1217,[1207,1211,1215],[348.1,348.0,347.0],13,3.8,2.2)
    b4+=along_x(1205,1217,[1207,1211,1215],[354.5,354.1,353.4],-9,1.9,2.2)
    b4*=Y<356
    c1=along_x(1194,1208,[1196,1201,1206],[223.9,224.0,224.1],14,2.55,2.5)
    c3=along_x(1246,1253,[1248,1250,1251],[220.3,220.3,220.7],-11,2.0,1.5)
    c3*=Y>=218
    c4= -5*tap(Y,205,216,2.5)*bump(X-interp([207,209,212,214],[1263,1262.5,1262,1261.6],Y),1.9)
    c4+=12*tap(Y,205,216,2.5)*bump(X-interp([207,209,212,214],[1260,1259,1258.1,1257.7],Y),2.1)
    c4*=X>=1256
    d2=edge_transport(base,[258,263,275,282,288,292],
                      [1283.5,1286,1290.5,1292.5,1294.5,1294.5],
                      [0,1.7,2.5,2.0,.8,0],8)
    d4=along_x(1237,1250,[1239,1243,1248],[344.3,344,343.7],-12,2.5,2)
    d4*=Y<347
    d5= 13*tap(Y,264,277,3.5)*bump(X-1261.7,2.3)
    d5*= (X>=1260)&(X<=1263)
    g={'A4':a4,'D2':d2}
    l=dict(zip((k for k in CASES if k not in GEOM),(a2,a3,b3,b4,c1,c3,c4,d4,d5)))
    return {k:g[k] if k in g else np.repeat(l[k][...,None],3,axis=-1) for k in CASES}

def prepare(base):
    masks={};out=base.copy(); used=np.zeros(SHAPE[:2],bool)
    rec=[];boxes=[]
    for i,(k,d) in enumerate(fields(base).items(),1):
        m=np.max(np.abs(d),axis=-1)>1e-8
        assert m.any() and not np.any(used&m),k
        assert not any(np.any(m&g) for g in GUARDS.values()),k
        v=base[m]+d[m]
        assert v.min()>=0 and v.max()<=255,k
        q=int(np.any(np.rint(v)!=base[m],axis=-1).sum())
        assert q>0,k
        masks[k]=m;used|=m;out[m]=v
        y,x=np.where(m)
        l,t,r,b=int(x.min()+876),int(y.min()+175),int(x.max()+877),int(y.max()+176)
        boxes.append((f'{i:02} {k}',l-5,t-5,r+5,b+5))
        rec.append((f'{i:02}',k,'geometry' if k in GEOM else 'relief',int(m.sum()),q,l,t,r-1,b-1))
    pix=np.rint(out)
    changed=(pix!=base).any(axis=-1)
    assert changed.sum()==sum(row[4] for row in rec) and len(rec)==len(CASES)==11
    controls=list(audit(base,[('1044',pix)]))
    controls.extend(('1044',n,'clear',int((changed&m).sum()),'changed pixels') for n,m in GUARDS.items() if n not in MASKS)
    assert all(r[2]=='clear' for r in controls),controls
    return pix,changed,rec,boxes,controls

def table(path,header,rows):
    with open(path,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(header);w.writerows(rows)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('original',type=Path);p.add_argument('base',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--preflight',action='store_true',help='CSV checks only; no image files')
    a=p.parse_args()
    base=np.array(Image.open(a.base).convert('RGB'),float)
    assert base.shape==SHAPE and not a.out.exists()
    pix,changed,rec,boxes,controls=prepare(base)
    a.out.mkdir()
    table(a.out/'campos_1044.csv',('map','id','type','support','changed_pixels','x0','y0','x1','y1'),rec)
    table(a.out/'controles_1044.csv',('trial','control','result','value','measure'),controls)
    print(f'{changed.sum()} projected/changed pixels; {len(rec)} non-overlapping fields; {len(controls)} protected controls')
    if a.preflight:return
    r=registered(a.original)
    red=.42*base+.58*255
    red[changed]=[211,38,34]
    asim(pix).save(a.out/'CONJUNTO_1044_ESTUDIO.png',optimize=True)
    pack=(r,base,pix,red,(r+pix)*.5)
    labels=('ORIGINAL','992 RETENIDA','1044 CANDIDATA','ROJO vs 992','SUPERPOSICION 50%')
    sheet(a.out/'CONJUNTO_1044_PIE.jpg',pack,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(a.out/'CONJUNTO_1044_RECORTES.jpg',pack,boxes,4,labels)

if __name__=='__main__':main()
