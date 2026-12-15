"""One pass: B2 continuous upper contour and separate D5 skin repair."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates
H=Path(__file__).resolve().parent
sys.path[:0]=[str(H.parents[1]/'anchos-registrados/scripts'),
             str(H.parents[3]/'conjunto/materiales/lote-diez-encajes/scripts')]
from medir_bordes import sample as scan,detect
from estudio_cunas_y_perfil_f3 import OX,OY,ease,byte,panel,mark_red,sample

LUMA=np.array([.213,.715,.072])
K='PIE_CURVAS_B2_D5'
def edge_points(rows,key):
    rest=[]
    for r in rows:
        x,y,nx,ny=(float(r[k]) for k in ('x','y','nx','ny'))
        s=float(r[key])/np.hypot(nx,ny)
        rest.append((x+s*nx,y+s*ny))
    return np.asarray(rest).T

def b2(a,x,y,rows):
    # Honor both attached ends: signed correction fitted as a single smooth bump.
    x0,v0=edge_points(rows,'base_px'); xr,vr=edge_points(rows,'ref_px')
    assert np.all(np.diff(x0)>0) and np.all(np.diff(xr)>0)
    old=PchipInterpolator(x0,v0)(np.clip(x,x0[0],x0[-1]))
    ref=PchipInterpolator(xr,vr)(np.clip(x,xr[0],xr[-1]))
    t=(x-x0[0])/(x0[-1]-x0[0])
    bump=np.sin(np.pi*np.clip(t,0,1))**2
    want=np.clip(ref-old,-2.8,0)*bump
    rel=y-old
    # Change only the upper boundary zone. The lower edge and overlaps are excluded.
    band=ease((rel+6)/3.0)*ease((7-rel)/3.5)
    domain=(t>0)&(t<1)&(rel>-6)&(rel<7)&(want<0)
    displacement=want*band*domain
    z=sample(a,x,y-displacement)
    z[~domain]=a[~domain]
    return z,domain

def d5(a,x,y):
    # Reference validation: the pale plane is skin up to the shaded edge.
    # Limit the patch to the detached dark streak to the skin side; leave the contact shadow.
    left=1257.8+.06*(y-275)
    right=1267.0+.11*(y-275)
    local=a@LUMA
    mask=(y>=265)&(y<=289)&(x>left)&(x<right)
    core=ease((x-left)/2.8)*ease((right-x)/2.3)*ease((y-265)/6)*ease((289-y)/5)
    # Reconstruct the skin plane using the adjacent unchanged skin, not lightening the strap.
    proto=sample(a,1254.5+.32*(x-1259),y)
    ref_l=proto@LUMA
    blend=core*mask*ease((ref_l-local-9)/27)
    z=a+(proto-a)*blend[...,None]
    return z,mask

def main():
    before,ref,border,out=map(Path,sys.argv[1:])
    out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB'); a=np.asarray(b,float); raw=np.asarray(Image.open(ref).convert('RGB'),float)
    yy,xx=np.indices(a.shape[:2],dtype=float);x,y=xx+OX,yy+OY
    with border.open() as f:
        rows=[r for r in csv.DictReader(f) if r['strap']=='B' and r['side']=='left'
              and r['stable_three']=='1' and 22<=float(r['axis_px'])<=42]
    assert len(rows)==11
    bv,bm=b2(a,x,y,rows);dv,dm=d5(a,x,y)
    assert not np.any(bm&dm)
    z=byte(bv+dv-a); pic=Image.fromarray(z)
    zf=z.astype(float)
    assert np.array_equal(z[~(bm|dm)],byte(a)[~(bm|dm)])
    counts=[int(np.any(z!=a,axis=-1)[m].sum()) for m in (bm,dm)]
    assert min(counts)>0
    m=(237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy)
    o=Image.fromarray(byte(np.stack([map_coordinates(raw[...,k],m,order=1) for k in range(3)],-1)))
    pics=[o,b,pic,mark_red(b,pic),Image.blend(o,b,.5),Image.blend(o,pic,.5)]
    labels=['Original','982','987','Red vs 982','Original / 982 (50%)','Original / 987 (50%)']
    for name,box,s in [('B2',(224,85,340,153),4),('D5',(348,43,434,136),4),('PIE',(0,0,b.width,b.height),1)]:
        panel(pics,labels,box,s,3).save(out/f'{K}_{name}.jpg',quality=93)
    pic.save(out/f'{K}_ESTUDIO.png')
    with (out/'medida_987.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['check','station','reference','982','987'])
        for r in rows:
            st=tuple(float(r[k]) for k in ('x','y','nx','ny'))
            e,why=detect(scan(zf,st,[-2,-1,0,1,2]),(-31,-9),-1)
            w.writerow(['B2 upper normal px',r['axis_px'],r['ref_px'],r['base_px'],round(e[0],2) if e else why])
        for x0,y0 in ((1263,273),(1263,276),(1263,279),(1270,276),(1254,276)):
            ix=(y0-OY,x0-OX)
            w.writerow(['D5 luminance',f'{x0}/{y0}',round(float(np.asarray(o)[ix]@LUMA),2),
                        round(float(a[ix]@LUMA),2),round(float(zf[ix]@LUMA),2)])
    print('changed B2 / D5',*counts)
if __name__=='__main__':main()
