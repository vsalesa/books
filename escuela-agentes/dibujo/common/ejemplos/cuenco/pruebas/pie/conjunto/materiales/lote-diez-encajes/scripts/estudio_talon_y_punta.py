"""One pass each for heel occlusion and toe-end footbed/cane boundary."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
from estudio_cunas_y_perfil_f3 import OX,OY,ease,byte,rail,sample,polygon,panel,mark_red

def heel(a,x,y):
    # Rebuild the wedge of footbed that should appear in front of the turning leather.
    apron=[(1248,334),(1259,330),(1270,326),(1279,325),(1287,322),(1291,320),
           (1294,321),(1294,326),(1291,331),(1284,336),(1275,340),(1262,342),(1253,341)]
    m=gaussian_filter(polygon(apron,a),1.05)
    domain=(x>=1244)&(x<=1298)&(y>=317)&(y<=345)
    m*=domain
    plate=sample(a,1252+(x-1271)*.39,335.5+(y-331)*.36)
    face=(7+10*ease((x-1271)/26))*ease((y-323)/11)
    plate+=face[...,None]
    lip=rail([(1244,336),(1259,331),(1273,328),(1284,325),(1292,321),(1297,320)],x)
    plate-=12*np.exp(-((y-lip-1.6)/1.9)**2)[...,None]
    return a+(plate-a)*m[...,None],domain

def forefoot(a,x,y):
    old=[(907,395),(914,397),(925,402),(938,407),(950,409),(961,408),(972,408)]
    new=[(907,395),(914,395),(925,398),(938,401),(950,404),(961,405),(972,408)]
    lo,hi=rail(old,x),rail(new,x)
    plate_edge=ease((y-hi+.55)/2.0)*ease((lo+6-y)/8.5)
    taper=ease((x-906)/10)*ease((973-x)/14)
    take=plate_edge*taper
    # Draw the face from existing cane just below its old border, leaving its lower contour intact.
    straw=sample(a,x,np.maximum(lo+1,y+(lo-hi)*.78))
    plane=straw-(5+4*ease((y-hi)/6))[...,None]
    domain=(x>906)&(x<973)&(y>=391)&(y<=415)
    take*=domain
    return a+(plane-a)*take[...,None],domain

def main():
    before,ref,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB'); a=np.asarray(b,float)
    yy,xx=np.indices(a.shape[:2],dtype=float); x,y=xx+OX,yy+OY
    raw=np.asarray(Image.open(ref).convert('RGB'))
    source=Image.fromarray(np.stack([map_coordinates(raw[...,k],[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy],order=1) for k in range(3)],-1))
    w1,m1=heel(a,x,y);w2,m2=forefoot(a,x,y)
    assert not np.any(m1&m2)
    one,two=byte(w1),byte(w2)
    for pic,mask in [(one,m1),(two,m2)]: assert np.array_equal(pic[~mask],byte(a)[~mask])
    i1,i2=map(Image.fromarray,(one,two))
    key='PIE_TALON_Y_PUNTA'
    i1.save(out/f'{key}_976.png');i2.save(out/f'{key}_977.png')
    for pic,box,title,label in [(i1,(356,126,431,178),'976','TALON'),(i2,(23,210,109,251),'977','PUNTA')]:
        panel([source,b,pic,mark_red(b,pic),Image.blend(source,b,.5),Image.blend(source,pic,.5)],
              ['Original','973',title,'Red vs 973','Original / 973 (50%)',f'Original / {title} (50%)'],box,4,3).save(out/f'{key}_{label}.jpg',quality=95)
    panel([source,b,i1,i2,Image.blend(source,i1,.5),Image.blend(source,i2,.5)],
          ['Original','973','976: heel','977: toe-end rim','Original / 976 (50%)','Original / 977 (50%)'],(0,0,b.width,b.height),1,3).save(out/f'{key}_PIE.jpg',quality=94)
    for n,z in [('976',one),('977',two)]:
        diff=np.max(abs(z.astype(float)-a),axis=-1)
        print(n,int((diff>0).sum()),int((diff>=6).sum()))
    for px,py in [(1279,331),(1286,326),(1259,336),(932,402),(946,405),(953,405)]:
        win=(abs(x-px)<=2)&(abs(y-py)<=2)
        print(px,py,[round(float(np.median(v[win]@np.array([.213,.715,.072]))),1) for v in (a,np.asarray(source),one,two)])

if __name__=='__main__':main()
