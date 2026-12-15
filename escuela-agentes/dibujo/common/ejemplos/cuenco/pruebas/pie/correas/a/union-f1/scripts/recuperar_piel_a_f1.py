"""Recover the F1 receiving plane from the pre-warp control, not the reference image."""
from pathlib import Path
import csv,sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
H=Path(__file__).resolve().parent
sys.path[:0]=[str(H.parents[2]/'conjunto/anchos-registrados/scripts'),
    str(H.parents[3]/'conjunto/materiales/lote-diez-encajes/scripts')]
from medir_bordes import sample as scan,detect
from estudio_cunas_y_perfil_f3 import OX,OY,ease,byte,panel,mark_red

KEY='PIE_A_REVERSION_PIEL_F1'
def main():
    before, warp, baseline, reference, out=map(Path,sys.argv[1:])
    out.mkdir(parents=True,exist_ok=True)
    imgs=[Image.open(p).convert('RGB') for p in (before,warp,baseline,reference)]
    old,joined,base,ref=[np.asarray(z,float) for z in imgs]
    assert old.shape==joined.shape==base.shape
    yy,xx=np.indices(base.shape[:2],dtype=float); x,y=xx+OX,yy+OY
    inherited=np.any(old!=joined,axis=-1)&np.all(joined==base,axis=-1)
    # This is an exclusion mask for the local receiver. It is not a leather-width measurement.
    # Stay left of the visible leather mass, exclude its bottom turn and the opposite diagonal.
    support=(x>=1041)&(x<1063)&(y>344)&(y<378)&inherited
    w=support*ease((y-344)/6)*ease((378-y)/6)*ease((1063-x)/6)
    z=byte(base+(old-base)*w[...,None])
    changed=np.any(z!=base,axis=-1)
    assert changed.any()
    assert np.array_equal(z[~support],byte(base)[~support])
    assert np.all(joined[changed]==base[changed])
    assert np.all(z[x>=1063]==base[x>=1063])
    study=Image.fromarray(z)
    coords=[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy]
    reference_img=Image.fromarray(byte(np.stack([map_coordinates(ref[...,k],coords,order=1) for k in range(3)],-1)))
    i=imgs[2]; pics=[reference_img,i,study,mark_red(i,study),Image.blend(reference_img,i,.5),Image.blend(reference_img,study,.5)]
    labels=['Original','982','986','Red vs 982','Original / 982 (50%)','Original / 986 (50%)']
    for label,box,k in [('A',(150,161,256,222),4),('PIE',(0,0,i.width,i.height),1)]:
        panel(pics,labels,box,k,3).save(out/f'{KEY}_{label}.jpg',quality=95)
    study.save(out/f'{KEY}_ESTUDIO.png')
    with (out/'medida_986.csv').open('w',newline='') as f:
        writer=csv.writer(f);writer.writerow(['y','image','dark_transition_x','local_floor_px','detection'])
        for y in range(345,378,2):
            for name,img,is_ref in [('original',ref,True),('980',old,False),('982',base,False),('986',z.astype(float),False)]:
                q,why=detect(scan(img,(1063,y,1,0),[-2,-1,0,1,2],is_ref or None),(-16,17),-1)
                writer.writerow([y,name,round(1063+q[0],2) if q else '',round(q[1],2) if q else '',why])
    print('Restored',int(changed.sum()),'px changed in 981 and untouched in 982')
if __name__=='__main__':main()
