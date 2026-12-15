"""One study focused on strap widths; reference is used only in the comparison."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[4]/"conjunto/materiales/lote-diez-encajes/scripts"))
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates
from estudio_cunas_y_perfil_f3 import OX,OY,ease,byte,rail,sample,panel,mark_red

# Axis-aligned coordinates here are construction guides, not measurements.
# Comparison normals are frozen independently below.
GUIDES={
'A':('x',(1041,1126,307,393),
 [(307,1052,1092,1052,1092),(317,1054,1101,1055,1109),(330,1058,1105,1063,1113),
  (347,1061,1111,1067,1117),(362,1057,1113,1066,1116),
  (374,1053,1110,1063,1111),(383,1051,1100,1051,1100),(393,1054,1087,1054,1087)]),
'B':('y',(1096,1194,262,352),
 [(1096,273,307,273,307),(1112,274,310,274,305),(1131,277,312,275,309),
  (1151,283,322,282,321),(1167,290,332,288,327),(1182,300,340,297,338),
  (1194,308,347,308,347)]),
'C':('y',(1145,1228,182,242),
 [(1145,173,196,173,196),(1162,184,211,182,211),(1178,191,217,188,216),
  (1196,202,226,198,226),(1213,209,234,205,232),
  (1221,213,236,212,234),(1228,216,239,216,239)]),
'D':('x',(1256,1310,250,326),
 [(250,1269,1285,1269,1285),(260,1270,1287,1272,1291),
  (273,1276,1290,1276,1298),(286,1280,1293,1278,1303),
  (299,1280,1297,1279,1303),(312,1272,1297,1273,1295),
  (321,1262,1293,1264,1292),(326,1260,1288,1260,1288)])}
NORMALS={
'A':[(1072,316,1,-.25),(1080,330,1,-.23),(1086,343,1,-.15),(1090,357,1,0),(1090,369,1,.1)],
'B':[(1117,293,-.35,1),(1134,300,-.40,1),(1151,306,-.46,1),(1168,317,-.62,1),(1185,327,-.66,1)],
'C':[(1142,191,-.45,1),(1166,201,-.43,1),(1194,212,-.35,1),(1213,218,-.27,1),(1226,222,-.20,1)],
'D':[(1273,254,1,-.40),(1280,270,1,-.35),(1283,283,1,-.22),(1286,296,1,0),(1280,310,1,.27)]}

def edit(a,x,y,orientation,box,rows):
    perp,along=(x,y) if orientation=='x' else (y,x)
    before_l,before_r,after_l,after_r=[rail([(r[0],r[k]) for r in rows],along) for k in range(1,5)]
    def inv(t): return (t-after_l)/np.maximum(after_r-after_l,1)
    frac=np.clip(inv(perp),0,1)
    delta=(before_l-after_l)*(1-frac)+(before_r-after_r)*frac
    # Carry the adjoining plane briefly with its edge, fading rather than sketching a contour.
    gate=ease((perp-after_l+13)/12)*ease((after_r-perp+13)/12)
    l,r,t,b=box
    gate*=ease((x-l)/3)*ease((r-x)/3)*ease((y-t)/3)*ease((b-y)/3)
    v=perp+gate*delta
    return (sample(a,v,y) if orientation=='x' else sample(a,x,v)),gate

def triplestations(source,base,new,name,out):
    im=Image.new('RGB',(3*337,5*101),'white');d=ImageDraw.Draw(im)
    for i,st in enumerate(NORMALS[name]):
        cx,cy,dx,dy=st;t=np.arange(-40,41);q=np.arange(-7,8)
        tt,qq=np.meshgrid(t,q)
        n=np.hypot(dx,dy);dx,dy=dx/n,dy/n
        sx=cx+tt*dx-qq*dy;sy=cy+tt*dy+qq*dx
        for j,(img,label) in enumerate(zip((source,base,new),('Original','980','981'))):
            u,v=j*337,i*101
            px=sample(np.asarray(img,float),sx,sy)
            im.paste(Image.fromarray(byte(px)).resize((324,60)),(u,v+34))
            d.text((u+2,v+2),f'{name}{i+1} {label}',fill='black')
            for z in range(-35,36,5):
                p=u+4*(z+40);d.line((p,v+28,p,v+35),fill='red');d.text((p-6,v+15),str(z),fill='black')
    im.save(out,quality=95)

def main():
    before,ref,out=map(Path,sys.argv[1:4]);out.mkdir(parents=True,exist_ok=True)
    b=Image.open(before).convert('RGB'); a=np.asarray(b,float);yy,xx=np.indices(a.shape[:2],dtype=float);x,y=xx+OX,yy+OY
    z=a.copy(); occupied=np.zeros_like(x,bool)
    for name,(direction,box,rows) in GUIDES.items():
        p,m=edit(a,x,y,direction,box,rows)
        mask=np.any(byte(p)!=byte(a),axis=-1)&(m>0)
        # A and B intersect geometrically; the nearer strap A owns its silhouette.
        mask&=~occupied
        occupied|=mask
        z[mask]=p[mask]
        print(name,int(mask.sum()))
        assert mask.any(), name
    raw=np.asarray(Image.open(ref).convert('RGB'))
    source=Image.fromarray(np.stack([map_coordinates(raw[...,k],[237.47354+1.32193154*yy+.03077790*xx,1222.65518+1.3210791*xx-.03008875*yy],order=1) for k in range(3)],-1))
    pic=Image.fromarray(byte(z));red=mark_red(b,pic);key='PIE_ANCHOS_CORREAS'
    pic.save(out/f'{key}_ESTUDIO.png')
    labels=['Original','980','981','Red vs 980','Original / 980 (50%)','Original / 981 (50%)']
    boxes={'A':(155,126,255,219),'B':(217,85,333,183),'C':(265,0,367,76),'D':(369,75,434,155),'PIE':(0,0,b.width,b.height)}
    for label,box in boxes.items():
        panel([source,b,pic,red,Image.blend(source,b,.5),Image.blend(source,pic,.5)],labels,box,1 if label=='PIE' else 3,3).save(out/f'{key}_{label}.jpg',quality=94)
        if label!='PIE':
            triplestations(source,b,pic,label,out/f'{key}_{label}_NORMALES.jpg')
    print("Combined",int(occupied.sum()))

if __name__=='__main__':main()
