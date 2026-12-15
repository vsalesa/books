"""One local C correction from a persistent station pair; leave the instep diagonal untouched."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
from lote_anchos_982 import paint, byte, panel, mark_red, OX, OY
from buscar_tramos_medibles import observed, search

def main():
    before,ref,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB'); a=np.asarray(b,float);raw=np.asarray(Image.open(ref).convert('RGB'),float)
    rec=search(raw,a,out/'barrido_982.csv')
    # Deterministic: median persistent C station, not the size of its error.
    matches=[row for row in rec if row[0]=='C' and row[-1]]
    assert len(matches)>=3, "No repeated homologous C width"
    _,t,st,original,base,*_=matches[len(matches)//2]
    shift=float(np.clip(np.mean(original)-np.mean(base),-3.15,3.15))
    assert abs((original[1]-original[0])-(base[1]-base[0]))<2
    yy,xx=np.indices(a.shape[:2],dtype=float);x,y=xx+OX,yy+OY
    dx,dy=np.asarray(st[2:])/np.linalg.norm(st[2:]);rail=[]
    for _,_,ss,_,bb,*_ in matches:
        q=(ss[0]-st[0])*(-dy)+(ss[1]-st[1])*dx
        n=(ss[0]-st[0])*dx+(ss[1]-st[1])*dy
        rail.append((q,bb[0]+n,bb[1]+n))
    z,keep=paint(a,x,y,st,sorted(rail),shift,shift,13)
    pic=Image.fromarray(byte(z));red=mark_red(b,pic);key='PIE_C_CENTRO_SIN_ENSANCHE'
    assert np.array_equal(byte(z)[keep],byte(a)[keep])
    coords=[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy]
    source=Image.fromarray(byte(np.stack([map_coordinates(raw[...,k],coords,order=1) for k in range(3)],-1)))
    pic.save(out/f'{key}_ESTUDIO.png')
    labels=['Original','982','983','Red vs 982','Original / 982 (50%)','Original / 983 (50%)']
    for label,box in {'C':(282,13,351,63),'PIE':(0,0,b.width,b.height)}.items():
        panel([source,b,pic,red,Image.blend(source,b,.5),Image.blend(source,pic,.5)],labels,box,1 if label=='PIE' else 4,3).save(out/f'{key}_{label}.jpg',quality=95)
    print("C station distance",t,"original",original,"base",base,"shift",shift)
    final,_,reason=observed(np.asarray(pic,float),st,'C')
    print("C final",final,reason,"changed",int(np.any(byte(z)!=a,axis=-1).sum()))
    assert np.any(byte(z)!=a)
    with (out/"medida_983.csv").open("w") as f:
        print("station,image,left_px,right_px,width_px,center_px",file=f)
        for key,row in [('original',original),('982',base),('983',final)]:
            if row is not None:print(f"C-{t:.0f},{key},{row[0]:.1f},{row[1]:.1f},{row[1]-row[0]:.1f},{np.mean(row):.1f}",file=f)
            else:print(f"C-{t:.0f},{key},,,,",file=f)

if __name__=='__main__':main()
