"""Repair only the exposed receiving plane in study 983; do not move leather again."""
from pathlib import Path
import csv, sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter1d
H = Path(__file__).resolve().parent
if len(H.parents)>3: sys.path[:0] = [str(H.parents[2] / 'conjunto/anchos-registrados/scripts'),
                str(H.parents[3] / 'conjunto/materiales/lote-diez-encajes/scripts')]
from medir_bordes import sample as scan, X, STEP
from buscar_tramos_medibles import observed
from estudio_cunas_y_perfil_f3 import ease, byte, panel, mark_red

def main():
    before, last, source, table, out = map(Path, sys.argv[1:])
    out.mkdir(parents=True, exist_ok=True)
    imgs = [Image.open(p).convert('RGB') for p in (before,last,source)]
    base, prior, original = [np.asarray(p,float) for p in imgs]
    data = {float(r['axis_distance_px']):r for r in csv.DictReader(table.open()) if r['strap']=='C'}
    def station(t):
        return tuple(float(data[t][k]) for k in ('x','y','nx','ny'))
    st=station(44)
    nvec=np.array(st[2:]); nvec/=np.linalg.norm(nvec)
    tvec=np.array([-nvec[1],nvec[0]])
    yy,xx=np.indices(base.shape[:2],dtype=float)
    dx,dy=xx+876-st[0],yy+175-st[1]
    n,q=nvec[0]*dx+nvec[1]*dy,tvec[0]*dx+tvec[1]*dy
    rows=[]
    for t in (40,42,44,46,48):
        sn=station(t)
        measured,_,_=observed(prior,sn,'C')
        if measured is None: continue
        p=np.array(sn[:2])-np.array(st[:2]); axis=np.array(sn[2:]); axis/=np.linalg.norm(axis)
        rows.append((p @ tvec, p @ nvec+float(data[t]['study_left'])*(axis @ nvec),
                     p @ nvec+measured[0]*(axis @ nvec)))
    assert len(rows)>=4,rows
    u,old,new=np.array(rows).T
    # Fit the nearby 982 skin only. The original does not supply pixels.
    old_plane=np.interp(q,u,old)
    border=np.interp(q,u,new)
    outside=(abs(q)<=8)&(n-old_plane<=-3)&(n-old_plane>=-9)
    assert outside.sum()>50
    h=lambda q,n: np.stack([np.ones_like(q),q,n,n*n],axis=-1)
    mat=h(q,n)
    skin=mat@np.linalg.lstsq(mat[outside],base[outside],rcond=None)[0]
    # Expand the fitting influence through the ghost, but stay outside leather.
    qlo,qhi=u.min(),u.max()
    domain=(q>qlo)&(q<qhi)&(n<border-.35)&(n>old_plane-4)&(border>old_plane+1)
    mask=ease(np.minimum(q-qlo,qhi-q)/1.6)*ease((border-.35-n)/1.35)*ease((n-old_plane+4)/2)
    mask*=domain
    after=byte(prior+(skin-prior)*mask[...,None])
    assert np.array_equal(after[~domain],byte(prior)[~domain])
    assert np.array_equal(after[domain&(n>=border)],byte(prior)[domain&(n>=border)])
    delta=np.any(after!=prior,axis=-1); assert delta.sum()>10
    key='PIE_C_RECEPTOR_RECONSTRUIDO'
    pic=Image.fromarray(after)
    pic.save(out/f'{key}_ESTUDIO.png')
    coords=[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy]
    ref=Image.fromarray(byte(np.stack([map_coordinates(original[...,k],coords,order=1) for k in range(3)],-1)))
    controls=[ref,imgs[1],pic,mark_red(imgs[1],pic),Image.blend(ref,imgs[1],.5),Image.blend(ref,pic,.5)]
    tags=['Original','983','984','Red vs 983','Original / 983 (50%)','Original / 984 (50%)']
    for label,box,k in [('C',(282,13,351,63),4),('PIE',(0,0,pic.width,pic.height),1)]:
        panel(controls,tags,box,k,3).save(out/f'{key}_{label}.jpg',quality=95)
    print('Receptor: changed pixels',delta.sum(),'anchors',len(rows))
    with (out/'medida_984.csv').open('w',newline='') as f:
        writer=csv.writer(f);writer.writerow(['station','image','left_px','right_px','width_px','center_px','outer_bright_excursion'])
        for t in (42,44,46):
            for name,img,r in [('original',original,True),('982',base,False),('983',prior,False),('984',after.astype(float),False)]:
                result,_,_=observed(img,station(t),'C',r)
                bright=''
                if name in ('983','984'):
                    line=np.median(scan(img,station(t),[-.5,0,.5]),axis=0)
                    d=gaussian_filter1d(line, .6/STEP,order=1)/STEP
                    use=(X>=-15)&(X<=-9.75)
                    bright=round(max(0,d[use].max()),2)
                vals=[*result,np.ptp(result),np.mean(result)] if result is not None else []
                writer.writerow([t,name,*([round(z,2) for z in vals] or ['']*4),bright])
if __name__=='__main__': main()
