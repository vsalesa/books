"""One study: rebuild the exterior edge of D, not a bilateral strap shift."""
from pathlib import Path
import csv,sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates
H=Path(__file__).resolve().parent
sys.path[:0]=[str(H.parents[2]/'conjunto/anchos-registrados/scripts'),
    str(H.parents[3]/'conjunto/materiales/lote-diez-encajes/scripts')]
from medir_bordes import sample as scan,detect
from estudio_cunas_y_perfil_f3 import OX,OY,ease,byte,sample,panel,mark_red

BAND=(0,23)
LEFT=(-20,0)
KEY='PIE_D_PERFIL_EXTERIOR'

def rows(p):
    with p.open() as f:
        return [r for r in csv.DictReader(f) if r['strap']=='D' and r['side']=='right' and r['stable_three']=='1' and 24<=float(r['axis_px'])<=42]

def rail_coords(r, key):
    x,y,nx,ny=(float(r[k]) for k in ('x','y','nx','ny'))
    step=float(r[key])/np.hypot(nx,ny)
    return y+step*ny,x+step*nx

def edge(x, knots):
    y,v=np.asarray(knots).T
    return PchipInterpolator(y,v)(np.clip(x,y[0],y[-1]))

def main():
    baseline, ref, table, out=map(Path,sys.argv[1:])
    out.mkdir(parents=True,exist_ok=True)
    b=Image.open(baseline).convert('RGB'); a=np.asarray(b,float)
    raw=np.asarray(Image.open(ref).convert('RGB'),float)
    aps=rows(table)
    assert len(aps)==10
    yp,xp=np.indices(a.shape[:2],dtype=float); y,x=yp+OY,xp+OX
    current=edge(y,[rail_coords(r,'base_px') for r in aps])
    target=edge(y,[rail_coords(r,'ref_px') for r in aps])
    # Compare homologous outline points by height. Preserve D4 and the contact with the sole.
    shift=np.clip(target-current,0,6)*.94*ease((y-273)/6)*ease((294-y)/5)
    new=current+shift
    # Carry the near edge of leather only. On the outside keep the existing background.
    distance=x-current
    leather_fade=ease((distance+8)/7)
    tex=sample(a,np.minimum(x-shift*leather_fade,current-1.6),y)
    new_alpha=ease((new-x+1.25)/2.5)
    near=ease((distance+8)/3)
    # Reveal no invented inner edge. The exterior coverage fills the newly covered strip.
    backdrop=sample(a,np.maximum(x,current+2.6),y)
    composite=backdrop+(tex-backdrop)*new_alpha[...,None]
    participation=near*ease((shift)/1.8)
    domain=(shift>0)&(x>current-8)&(x<new+1.25)
    z=byte(a+(composite-a)*(participation*domain)[...,None])
    assert np.array_equal(z[~domain],byte(a)[~domain])
    assert np.array_equal(z[y>=294],byte(a)[y>=294])
    assert np.array_equal(z[x<1275],byte(a)[x<1275])
    changed=np.any(z!=a,axis=-1);assert changed.any()
    pic=Image.fromarray(z)
    reg=(237.47354+1.32193154*yp+.03077790*xp,1222.65518+1.3210791*xp-.03008875*yp)
    original=Image.fromarray(byte(np.stack([map_coordinates(raw[...,k],reg,order=1) for k in range(3)],-1)))
    pictures=[original,b,pic,mark_red(b,pic),Image.blend(original,b,.5),Image.blend(original,pic,.5)]
    labels=['Original','982','985','Red vs 982','Original / 982 (50%)','Original / 985 (50%)']
    pic.save(out/f'{KEY}_ESTUDIO.png')
    for name,box,s in [('D',(363,77,434,157),4),('PIE',(0,0,b.width,b.height),1)]:
        panel(pictures,labels,box,s,3).save(out/f'{KEY}_{name}.jpg',quality=95)
    def station(r):
        return tuple(float(r[k]) for k in ('x','y','nx','ny'))
    def check(st,img,band,side,is_ref=False):
        result,_=detect(scan(img,st,[-2,-1,0,1,2],is_ref or None),band,side)
        return round(result[0],2) if result is not None else ''
    with (out/'medida_985.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['axis_px','side','reference','982','985'])
        for r in aps:
            st=station(r)
            w.writerow([r['axis_px'],'outer',check(st,raw,BAND,1,True),check(st,a,BAND,1),check(st,z.astype(float),BAND,1)])
        d4=(1286,296,1,0)
        for label,band,sign in [('left',(-16,0),-1),('right',(-1,21),1)]:
            w.writerow(['D4',label,check(d4,raw,band,sign,True),check(d4,a,band,sign),check(d4,z.astype(float),band,sign)])
    print('changed pixels',int(changed.sum()))
if __name__=='__main__':main()
