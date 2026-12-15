"""One ten-change study: masks are composed in memory, never rendered as variants."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates,gaussian_filter
from estudio_cunas_y_perfil_f3 import OX,OY,ease,byte,rail,sample,polygon,panel,mark_red

# Each bounded shape is manually diagnosed against the registered source. The
# reference is never read by the compositor; it is opened only for the cotejo.
def compose(base):
    a=np.asarray(base,float); yy,xx=np.indices(a.shape[:2],dtype=float);x,y=xx+OX,yy+OY
    volume=a.copy(); changed=[]
    def lay(name,pigment,m,box):
        x1,y1,x2,y2=box
        m=m*((x>=x1)&(x<=x2)&(y>=y1)&(y<=y2))
        old=byte(volume)
        volume[:]+=m[...,None]*(pigment-volume)
        px=int(np.any(byte(volume)!=old,axis=-1).sum())
        assert px,name
        changed.append((name,px,int((m>0).sum())))
        return m
    def shape(p,blur=.75): return gaussian_filter(polygon(p,a),blur)
    # 01: Fill the abrupt negative notch at the visible exit of B below A.
    m01=lay("01 A/B exit",sample(a,x+8.5,y+3.0),
        shape([(1083,276),(1090,272),(1094,272),(1098,275),(1096,280),(1092,282),(1089,282)]),(1080,269,1100,285))
    # 02: Reprofile the upper B arc without moving the lower edge.
    old=rail([(1095,273),(1110,274),(1125,275),(1140,280),(1155,288),(1174,298),(1185,302)],x)
    new=rail([(1095,273),(1110,274),(1125,277),(1140,282),(1155,288),(1174,295),(1185,302)],x)
    mask=ease((x-1095)/8)*ease((1185-x)/10)*ease((9-abs(y-old))/6)*(1-m01)
    lay("02 B upper arc",sample(a,x,y-(new-old)*mask),mask,(1095,266,1185,311))
    # 03: Clip B's spur using the adjacent receiving plane.
    lay("03 B end",sample(a,1225+(x-1214)*.26,344+(y-340)*.58),
        shape([(1209,345),(1214,341),(1216,336),(1220,340),(1222,346),(1218,350),(1212,351)]),(1206,335,1224,353))
    # 04: Remove the excess at the entrance of C, left of the knot.
    m04=lay("04 C entrance",sample(a,1229+(x-1235)*.24,236+(y-233)*.35),
        shape([(1228,234),(1234,232),(1238,226),(1241,225),(1242,229),(1238,233),(1234,237),(1229,237)]),(1225,224,1244,240))
    # 05: Establish the stopping edge between the outer turn and short end.
    lay("05 C knot return",sample(a,1254+(x-1252)*.31,231+(y-235)*.40)-13,
        shape([(1246,236),(1250,238),(1255,238),(1260,235),(1264,232),(1265,234),(1260,239),(1253,241),(1248,240)],.65)*(1-m04),(1243,230,1267,245))
    # 06: Make the two hanging cord sides meet in the lower loop, not an open hook.
    path=[(1238,301),(1241,303),(1240,308),(1239,313),(1239,315),(1236,317),
          (1234,315),(1232,311),(1234,307),(1235,310),(1236,313),(1237,311)]
    lay("06 C hanging loop",sample(a,1239+(x-1238)*.48,303+(y-310)*.28),
        shape(path,.53),(1229,298,1245,320))
    # 07: Remove the rectangular bite of D where the upper leather turns.
    lay("07 D inner edge",sample(a,1258+(x-1252)*.29,246+(y-240)*.55),
        shape([(1248,231),(1252,230),(1255,234),(1256,239),(1255,244),(1254,249),(1251,253),(1248,249)],1.0),(1245,228,1258,255))
    # 08: Shape the inner heel skin/strap silhouette without changing the heel seat.
    lay("08 Skin inside D",sample(a,1268+(x-1280)*.43,295+(y-301)*.74),
        shape([(1280,287),(1283,288),(1284,293),(1282,298),(1281,304),(1277,310),(1274,312),
               (1274,309),(1278,301),(1279,295)],.92),(1272,284,1286,313))
    # 09: Round and extend F4's short pad from the skin side only.
    old=rail([(907,366),(912,372),(918,377),(925,380),(932,381),(940,382)],x)
    new=rail([(907,366),(912,373),(918,379),(925,381.5),(932,382),(940,382)],x)
    m=ease((x-907)/6)*ease((940-x)/7)*ease((new+.5-y)/2.0)*ease((y-old+6)/6)
    lay("09 F4 pad",sample(a,x,np.minimum(y-(new-old)*m,old-1.6)),m,(906,365,941,385))
    # 10: Correct the outer sole outline, leaving the previously failed inner band alone.
    old=rail([(897,407),(905,413),(914,417),(925,421),(937,423),(946,424)],x)
    new=rail([(897,407),(905,414),(914,419),(925,423),(937,425),(946,424)],x)
    m=ease((x-897)/8)*ease((946-x)/7)*ease((new+.5-y)/1.8)*ease((y-old+5)/5)
    lay("10 Outer front sole",sample(a,x,np.minimum(y-(new-old)*m,old-1.75)),m,(897,405,946,427))
    assert len(changed)==10
    return byte(volume),changed

def main():
    before,ref,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB'); a=np.asarray(b)
    yy,xx=np.indices(a.shape[:2],dtype=float);z,changes=compose(b)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    source=Image.fromarray(np.stack([map_coordinates(raw[...,k],[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy],order=1) for k in range(3)],-1))
    pic=Image.fromarray(z);red=mark_red(b,pic);key='PIE_LOTE_DIEZ_ENCAJES'
    pic.save(out/f'{key}_ESTUDIO.png')
    boxes={'B':(197,89,355,183),'C':(333,30,400,146),'D':(360,46,417,145),'PUNTA':(14,183,77,253)}
    for label,box in boxes.items():
        panel([source,b,pic,red,Image.blend(source,b,.5),Image.blend(source,pic,.5)],
              ['Original','973','978','Red vs 973','Original / 973 (50%)','Original / 978 (50%)'],box,3,3).save(out/f'{key}_{label}.jpg',quality=94)
    panel([source,b,pic,red,Image.blend(source,b,.5),Image.blend(source,pic,.5)],
          ['Original','973','978','Red vs 973','Original / 973 (50%)','Original / 978 (50%)'],
          (0,0,b.width,b.height),1,3).save(out/f'{key}_PIE.jpg',quality=94)
    for row in changes: print(*row)
    print("Combined",int(np.any(z!=a,axis=-1).sum()))

if __name__=='__main__': main()
