"""One study with twelve distinct geometric changes; reference is only for review."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
from estudio_cunas_y_perfil_f3 import OX,OY,ease,byte,rail,sample,polygon,panel,mark_red

def compose(a,previous):
    yy,xx=np.indices(a.shape[:2],dtype=float);x,y=xx+OX,yy+OY;o=a.copy();report=[]
    def lay(name,pigment,m,box):
        x1,y1,x2,y2=box
        m*=((x>=x1)&(x<=x2)&(y>=y1)&(y<=y2))
        old=byte(o)
        o[:]+=(pigment-o)*m[...,None]
        px=int(np.any(byte(o)!=old,axis=-1).sum())
        assert px,name
        report.append((name,px))
    def shape(p,blur=.75): return gaussian_filter(polygon(p,a),blur)
    # 01 (corrección): restore the interrupted return itself rather than shaving
    # another edge. Build its base from the retained continuity control.
    p=shape([(1241,235),(1246,233),(1251,234),(1257,231),(1261,228),
             (1265,231),(1264,238),(1259,242),(1250,244),(1244,241)],.78)
    r=sample(previous,x-.5,y+.2)
    lay("01 C knot return",r-6*np.exp(-((y-240)/2.0)**2)[...,None],p,(1238,226,1268,247))
    # 02 (corrección): reconstruct the actual inner D boundary from the retained
    # plane and a narrow roll; don't apply a skin-colored strip on the leather.
    p=shape([(1278,284),(1284,284),(1288,289),(1286,297),(1284,305),
             (1279,313),(1274,315),(1271,312),(1275,303)],.84)
    t=rail([(1280,302),(1283,294),(1288,286)],x)
    r=sample(previous,x,y)
    roll=5*np.exp(-((y-t)/2.4)**2)*ease((x-1276)/4)
    lay("02 Inner D roll",r-roll[...,None],p,(1269,282,1290,318))
    # 03: Give the exposed underside of B a return distinct from its central face.
    q=rail([(1091,302),(1115,312),(1142,322),(1160,331),(1176,343)],x)
    m=ease((x-1091)/12)*ease((1176-x)/12)*np.exp(-((y-q+1.6)/2.7)**2)*ease((q+.9-y)/1.8)
    lay("03 B lower edge",sample(a,x,y-2.1)-12,m,(1091,296,1176,346))
    # 04: Localize the wedge projected by B onto the skin, keeping clear skin above.
    m=shape([(1113,314),(1127,315),(1145,321),(1161,332),(1168,338),
             (1152,333),(1136,325),(1124,321),(1114,320)],1.2)
    lay("04 B contact wedge",sample(a,x-1,y+1)-11,m,(1109,311,1171,341))
    # 05: Rebuild the bevel on the short diagonal C end (not the loop itself).
    m=shape([(1263,223),(1268,224),(1276,232),(1281,238),(1282,242),
             (1278,242),(1273,236),(1268,231),(1264,229)],.74)
    q=223+(x-1263)*.84
    bevel=9*np.exp(-((y-q)/1.9)**2)-5*ease((y-q)/3)
    lay("05 C short end bevel",sample(a,x-.9,y-.8)+bevel[...,None],m,(1260,221,1284,244))
    # 06: Rejoin the dark seating pocket behind the upper C attachment.
    m=shape([(1217,224),(1224,228),(1231,232),(1235,235),(1234,239),
             (1227,239),(1221,235),(1218,231)],.92)
    lay("06 Pocket behind C",sample(a,x+1.4,y-2.9)-8,m,(1214,222,1237,241))
    # 07: Taper the cropped strap at rear above the knot, independent of the inner heel edge.
    m=shape([(1280,195),(1284,195),(1287,200),(1285,206),(1282,212),
             (1279,214),(1279,210),(1281,205)],.8)
    lay("07 Rear upper C outline",sample(a,1290+(x-1283)*.5,y),m,(1278,192,1289,216))
    # 08: Shape the rear sole ridge without moving the external background boundary.
    m=shape([(1287,329),(1291,325),(1294,326),(1292,333),(1287,339),
             (1280,342),(1279,340),(1284,335)],.86)
    q=330-(x-1290)*.62
    roll=12*np.exp(-((y-q)/1.8)**2)-9*ease((y-q)/4)
    lay("08 Rear sole ridge",sample(a,x-1,y-1.6)+roll[...,None],m,(1276,323,1296,345))
    # 09: Give the small exterior toe a distinct round tip at the free edge.
    old=rail([(892,358),(897,363),(902,366),(908,370),(912,372)],x)
    new=rail([(892,358),(897,364),(902,368),(908,370),(912,372)],x)
    m=ease((x-891)/4)*ease((912-x)/5)*ease((new+.4-y)/1.8)*ease((y-old+6)/6)
    lay("09 F5 exterior pad",sample(a,x,np.minimum(y-(new-old),old-1.5)),m,(891,355,912,374))
    # 10: Open the negative triangular space between F5 and F4 only.
    m=shape([(910,365),(913,366),(916,370),(918,373),(915,377),
             (912,375),(909,371)],.67)
    lay("10 F5/F4 separation",sample(a,x-1.0,378+(y-370)*.25)-15,m,(907,362,920,379))
    # 11: Soft turn of the upper skin aperture below A (not the toe seating patch).
    m=shape([(1040,321),(1047,314),(1056,310),(1067,311),(1073,315),(1068,319),
             (1059,315),(1051,318),(1044,325)],1.1)
    lay("11 Skin aperture below A",sample(a,x+1,y+2)-9,m,(1038,308,1076,328))
    # 12: Connect the cast shadow behind the lifted heel, without painting the edge of the sole itself.
    m=shape([(1245,352),(1257,347),(1270,345),(1280,341),(1286,341),
             (1283,345),(1274,349),(1260,354),(1247,356)],1.7)
    lay("12 Heel ground contact",sample(a,x,y)-14,m,(1241,339,1289,358))
    assert len(report)==12
    return byte(o),report

def main():
    before,old,ref,out=map(Path,sys.argv[1:5]);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB'); a=np.asarray(b,float); previous=np.asarray(Image.open(old).convert('RGB'),float)
    z,report=compose(a,previous);pic=Image.fromarray(z);red=mark_red(b,pic)
    yy,xx=np.indices(a.shape[:2],dtype=float)
    raw=np.asarray(Image.open(ref).convert('RGB'))
    source=Image.fromarray(np.stack([map_coordinates(raw[...,k],[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy],order=1) for k in range(3)],-1))
    key='PIE_LOTE_DOCE_ENCAJES'
    pic.save(out/f'{key}_ESTUDIO.png')
    boxes={'EMPEINE':(157,111,312,181),'CORDON':(334,16,417,82),'TALON':(354,98,432,192),'PUNTA':(8,175,63,212),'PIE':(0,0,b.width,b.height)}
    for label,box in boxes.items():
        panel([source,b,pic,red,Image.blend(source,b,.5),Image.blend(source,pic,.5)],
              ['Original','978','979','Red vs 978','Original / 978 (50%)','Original / 979 (50%)'],box,1 if label=='PIE' else 3,3).save(out/f'{key}_{label}.jpg',quality=94)
    for row in report: print(*row)
    print("Combined",int(np.any(z!=a,axis=-1).sum()))

if __name__=='__main__': main()
