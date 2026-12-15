"""One diagnostic composition: fourteen independent changes with no isolated renders."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
from estudio_cunas_y_perfil_f3 import OX,OY,ease,byte,rail,sample,polygon,panel,mark_red

def compose(a,old):
    yy,xx=np.indices(a.shape[:2],dtype=float);x,y=xx+OX,yy+OY;o=a.copy();report=[]
    def lay(name,pigment,m,box):
        x1,y1,x2,y2=box
        m=m*((x>=x1)&(x<=x2)&(y>=y1)&(y<=y2))
        prev=byte(o)
        o[:]+=(pigment-o)*m[...,None]
        px=int(np.any(byte(o)!=prev,axis=-1).sum())
        assert px,name
        report.append((name,px))
    def shape(p,blur=.80): return gaussian_filter(polygon(p,a),blur)
    # 01: remove the previous dark patch; separate the toes on the actual skin edge.
    p=shape([(908,364),(913,363),(918,366),(921,373),(919,379),(914,378),(907,374)],1.0)
    b=old.copy()
    t=rail([(910,369.5),(913,373.5),(917,379),(920,381)],x)
    receiving=ease((y-t+.2)/1.7)*ease((t+4.4-y)/2.8)
    b-=((9*receiving)*ease((x-910)/2.3)*ease((921-x)/3))[...,None]
    lay("01 F4/F5 gap",b,p,(905,361,924,382))
    # 02: attach the short cast shadow to the existing sole edge, not to an offset path.
    p=ease((x-1240)/8)*ease((1299-x)/9)*ease((y-326)/6)*ease((359-y)/4)
    t=rail([(1240,353),(1250,350),(1260,348),(1270,345),(1280,340),
            (1290,333),(1298,325)],x)
    m=np.exp(-((y-t-1.6)/2.15)**2)*ease((y-t+.45)/1.35)
    lay("02 Anchored heel shadow",old-24*m[...,None],p,(1240,326,1299,359))
    # 03: extend the exterior F5 silhouette on its lateral plane, not its lower tip.
    p=shape([(891,340),(894,337),(898,337),(899,342),(897,347),(896,352),
             (895,359),(891,358),(890,352)],.78)
    r=sample(a,898+(x-892)*.54,y)
    lay("03 F5 lateral plane",r,p,(888,336,901,360))
    # 04: reconstruct the short contraform between F2 and F3 without moving the nail.
    p=shape([(965,377),(969,379),(971,384),(973,387),(972,391),
             (967,390),(966,388),(967,385),(965,383)],.66)
    r=sample(a,970+(x-968)*.4,393+(y-386)*.32)-12
    lay("04 F2/F3 negative space",r,p,(963,375,975,394))
    # 05: rebuild the front plane of the first toe where it rolls into the aperture.
    p=shape([(1032,373),(1038,373),(1044,375),(1048,378),(1048,382),
             (1044,385),(1038,388),(1035,386),(1038,381),(1036,378)],.93)
    r=sample(a,x-3.1,y-2.0)-8*ease((y-376)/11)[...,None]
    lay("05 F1 side plane",r,p,(1030,371,1051,390))
    # 06: show the curved boundary of the skin above the inner arch of A.
    p=shape([(1038,302),(1047,302),(1054,303),(1062,307),(1066,311),
             (1061,312),(1056,309),(1047,308),(1040,307)],.92)
    r=sample(a,x-1,y+5.0)-6
    lay("06 A inner arch opening",r,p,(1035,299,1068,315))
    # 07: reshape the broad distal B end into two connected faces, rather than sand off the tip.
    p=shape([(1191,324),(1204,324),(1213,328),(1219,332),(1220,337),
             (1216,340),(1210,340),(1203,338),(1198,334)],1.1)
    r=sample(a,x+1,y+3.1)
    t=rail([(1190,326),(1202,329),(1210,333),(1220,336)],x)
    face=8*np.exp(-((y-t)/2.6)**2)-9*ease((y-t)/5)
    lay("07 B distal fold",r+face[...,None],p,(1189,322,1223,342))
    # 08: mark the angled silhouette of the raised B-to-footbed transition.
    p=shape([(1188,345),(1194,348),(1202,350),(1210,348),(1217,343),
             (1219,346),(1214,353),(1207,356),(1200,356),(1193,353)],.83)
    r=sample(a,1197+(x-1200)*.62,350+(y-350)*.56)-6
    lay("08 B terminal seat",r,p,(1186,341,1221,358))
    # 09: give the primary knot face a wider center and a narrower return.
    p=shape([(1236,214),(1244,213),(1249,218),(1250,225),(1247,231),
             (1242,235),(1238,232),(1241,228),(1243,222),(1241,218)],.80)
    r=sample(a,1240+(x-1242)*.74,y+.8)
    v=13*np.exp(-((x-(1244-.18*(y-222)))/2.4)**2)-7*ease((x-1244)/5)
    lay("09 C main knot face",r+v[...,None],p,(1234,211,1253,238))
    # 10: shorten the silhouette of the short diagonal terminal (not its bevel).
    p=shape([(1278,235),(1284,238),(1285,243),(1282,245),(1279,243),(1277,239)],.75)
    r=sample(a,1277+(x-1280)*.45,247+(y-241)*.6)
    lay("10 C short terminal silhouette",r,p,(1275,233,1287,247))
    # 11: pull the external rear D contour inward while protecting its internal roll.
    p=shape([(1288,259),(1290,267),(1293,275),(1296,284),(1296,288),
             (1293,288),(1292,281),(1289,275),(1286,266)],1.0)
    r=sample(a,1298+(x-1290)*.60,y-1.0)
    lay("11 D external heel edge",r,p,(1284,257,1298,290))
    # 12: show a short receiving plane just in front of D, not a resampled heel rim.
    p=shape([(1256,332),(1267,326),(1277,324),(1282,320),(1285,320),
             (1286,323),(1282,327),(1275,329),(1268,333),(1261,335)],.71)
    r=sample(a,1256+(x-1267)*.34,335+(y-329)*.30)
    r+=(9*ease((y-321)/9))[...,None]
    lay("12 D footbed plane",r,p,(1253,318,1288,338))
    # 13: draw the actual front side plane by organizing its values, not by moving its outer edge.
    t=rail([(891,401),(901,407),(915,413),(927,416),(939,420),(948,420)],x)
    m=ease((x-891)/9)*ease((948-x)/9)*ease((y-t+.75)/2.0)*ease((t+7-y)/4)
    r=sample(a,x,y+1.0)-17*ease((y-t)/4.3)[...,None]
    lay("13 Front sole side plane",r,m,(891,400,948,428))
    # 14: restore a slender sole-top break immediately before A, away from the wedge under the toe.
    p=shape([(1013,402),(1024,401),(1035,398),(1044,397),(1051,395),
             (1053,397),(1047,400),(1036,402),(1025,404),(1015,405)],.70)
    r=sample(a,x,y-1.6)+8
    lay("14 Footbed break before A",r,p,(1010,392,1055,407))
    assert len(report)==14
    return byte(o),report

def main():
    before,old,ref,out=map(Path,sys.argv[1:5]);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB'); a=np.asarray(b,float)
    z,report=compose(a,np.asarray(Image.open(old).convert('RGB'),float))
    pic=Image.fromarray(z);red=mark_red(b,pic)
    yy,xx=np.indices(a.shape[:2],dtype=float);raw=np.asarray(Image.open(ref).convert('RGB'))
    source=Image.fromarray(np.stack([map_coordinates(raw[...,k],[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy],order=1) for k in range(3)],-1))
    key="PIE_LOTE_CATORCE_ENCAJES"
    pic.save(out/f"{key}_ESTUDIO.png")
    labels=['Original','979','980','Red vs 979','Original / 979 (50%)','Original / 980 (50%)']
    boxes={'EMPEINE':(151,117,356,184),'CORDON':(345,24,414,77),'TALON':(360,77,432,187),'PUNTA':(11,154,181,256),'PIE':(0,0,b.width,b.height)}
    for label,box in boxes.items():
        panel([source,b,pic,red,Image.blend(source,b,.5),Image.blend(source,pic,.5)],labels,box,1 if label=='PIE' else 3,3).save(out/f"{key}_{label}.jpg",quality=94)
    for row in report: print(*row)
    print("Combined",int(np.any(z!=a,axis=-1).sum()))

if __name__=="__main__":main()
