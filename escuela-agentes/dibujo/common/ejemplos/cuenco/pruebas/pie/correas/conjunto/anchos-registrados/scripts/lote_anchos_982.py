"""One study with two measured profile corrections; remap leather, not the receiver."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates
from medir_bordes import sample as scan,detect,WINDOWS

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[3]/"conjunto/materiales/lote-diez-encajes/scripts"))
from estudio_cunas_y_perfil_f3 import OX,OY,ease,byte,rail,sample,panel,mark_red
from lote_anchos_981 import NORMALS

def observed(im,st,key,i,reference=False):
    p=scan(im,st,[-2,-1,0,1,2],reference or None)
    a,_=detect(p,WINDOWS[key][i][0],-1)
    b,_=detect(p,WINDOWS[key][i][1],1)
    return (a[0],b[0]) if a and b else None

def coordinates(st,x,y):
    se=np.asarray(st[2:],float);se/=np.linalg.norm(se)
    dx,dy=se
    return (x-st[0])*dx+(y-st[1])*dy, -(x-st[0])*dy+(y-st[1])*dx, dx, dy

def profile_rails(a,st,key,i,extent):
    strong=observed(a,st,key,i);assert strong, key
    dx,dy=np.asarray(st[2:])/np.linalg.norm(st[2:])
    picks=[(0,*strong)]
    for q in (-extent,-extent*.5,extent*.5,extent):
        nearby=(st[0]-dy*q,st[1]+dx*q,*st[2:])
        pair=observed(a,nearby,key,i)
        if pair and np.max(np.abs(np.asarray(pair)-strong))<5+abs(q)*.24:
            picks.append((q,*pair))
    if len(picks)<3: raise ValueError(f"{key}: insufficient neighboring stable scans")
    return sorted(picks)

def paint(a,x,y,st,picks,add_left,add_right,extent):
    n,q,nx,ny=coordinates(st,x,y)
    l=rail([(i,a) for i,a,_ in picks],q)
    r=rail([(i,b) for i,_,b in picks],q)
    # The operation is anchored at the measured station and fades before its neighbors.
    taper=ease((extent-np.abs(q))/extent)
    ld=l+add_left*taper;rd=r+add_right*taper
    old=ease((n-l+.8)/1.6)*ease((r-n+.8)/1.6)
    new=ease((n-ld+.8)/1.6)*ease((rd-n+.8)/1.6)
    # Move only the edge bands. Keep the central leather surface and main grain unchanged.
    edge_band=np.where(n<(l+r)/2,ld-l,rd-r)
    edge_dist=np.minimum(np.abs(n-ld),np.abs(n-rd))
    src=n-edge_band*ease((8-edge_dist)/8)
    src=np.clip(src,l+1.25,r-1.25)
    leather=sample(a,x+(src-n)*nx,y+(src-n)*ny)
    # Sample the receiver on the correct side separately. The skin/background
    # does not enter the leather transform, nor is the surrounding raster warped.
    revealed=np.maximum(old-new,0)
    recv_pos=np.where(n<(l+r)/2,np.minimum(n,l-2.),np.maximum(n,r+2.))
    receiver=sample(a,x+(recv_pos-n)*nx,y+(recv_pos-n)*ny)
    paint_mask=new*ease((9-edge_dist)/7)*ease((extent-np.abs(q))/.9)
    z=a+(receiver-a)*revealed[...,None]
    z+=(leather-z)*paint_mask[...,None]
    keep=(abs(q)>=extent)|((old==0)&(new==0))
    z[keep]=a[keep]
    return z,keep

def main():
    before,ref,out=map(Path,sys.argv[1:5]);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB'); a=np.asarray(b,float); raw=np.asarray(Image.open(ref).convert('RGB'),float)
    yy,xx=np.indices(a.shape[:2],dtype=float);x,y=xx+OX,yy+OY
    sb,sd=NORMALS['B'][1],NORMALS['D'][3]
    b_ref=observed(raw,sb,'B',1,True);d_ref=observed(raw,sd,'D',3,True)
    b_base=observed(a,sb,'B',1);d_base=observed(a,sd,'D',3)
    assert all([b_ref,d_ref,b_base,d_base])
    def midpoint(st,e):
        u=np.asarray(st[2:],float);u/=np.linalg.norm(u)
        return np.asarray(st[:2])+u*np.mean(e)
    ref_dist=np.linalg.norm(midpoint(sb,b_ref)-midpoint(sd,d_ref))
    base_dist=np.linalg.norm(midpoint(sb,b_base)-midpoint(sd,d_base))
    bw=(b_ref[1]-b_ref[0])*base_dist/ref_dist
    delta=np.clip((bw-(b_base[1]-b_base[0]))/2,0,3.2)
    shift=np.clip(np.mean(d_ref)-np.mean(d_base),-3.1,3.1)
    bv,bkeep=paint(a,x,y,sb,profile_rails(a,sb,'B',1,15),-delta,delta,15)
    dv,dkeep=paint(a,x,y,sd,profile_rails(a,sd,'D',3,12),shift,shift,12)
    assert not np.any(~bkeep & ~dkeep)
    z=byte(bv+dv-a);assert np.array_equal(z[bkeep&dkeep],byte(a)[bkeep&dkeep])
    pic=Image.fromarray(z);red=mark_red(b,pic);key='PIE_ANCHOS_SEPARADOS'
    coords=[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy]
    source=Image.fromarray(byte(np.stack([map_coordinates(raw[...,k],coords,order=1) for k in range(3)],-1)))
    pic.save(out/f'{key}_ESTUDIO.png')
    labels=['Original','981','982','Red vs 981','Original / 981 (50%)','Original / 982 (50%)']
    for label,box in {'B':(221,99,309,155),'D':(364,90,434,153),'PIE':(0,0,b.width,b.height)}.items():
        panel([source,b,pic,red,Image.blend(source,b,.5),Image.blend(source,pic,.5)],labels,box,1 if label=='PIE' else 4,3).save(out/f'{key}_{label}.jpg',quality=95)
    print('B2 reference',b_ref,'base',b_base,'target_width',round(bw,2),'candidate',observed(z.astype(float),sb,'B',1))
    print('D4 reference',d_ref,'base',d_base,'center_shift target',round(shift,2),'candidate',observed(z.astype(float),sd,'D',3))
    print('Changed pixels',int(np.any(z!=a,axis=-1).sum()))

if __name__=='__main__':main()
