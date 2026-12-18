"""One study from retained 992. Replace analytic boundary fields, not raster strips."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.interpolate import PchipInterpolator
from scipy.special import expit
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import X,Y,registered,asim,lum,ease
def sheet(path, images, boxes, zoom, labels):
    width=max(b[3]-b[1] for b in boxes)*zoom+4
    height=sum((b[4]-b[2])*zoom+17 for b in boxes)+24
    c=Image.new('RGB',(width*5,height),'#eee6da')
    d=ImageDraw.Draw(c)
    for i,n in enumerate(labels):
        d.text((width*i+3,4),n,fill='#302219')
    at=24
    for name,l,t,r,b in boxes:
        d.text((3,at),name,fill='#302219');at+=17
        for i,v in enumerate(images):
            im=asim(v[t-175:b-175,l-876:r-876]).resize(((r-l)*zoom,(b-t)*zoom),Image.Resampling.NEAREST)
            c.paste(im,(i*width,at))
        at+=(b-t)*zoom
    c.save(path,quality=87,optimize=True)

# Axis (0=y / 1=x), fixed stations, and boundaries (old path, desired path,
# old contrast, desired contrast, old/desired transition rolloff).
F={
'A1':(0,[983,989,997,1005,1014,1022,1032,1038],[
 ([293,294,295,295,293,299,301,302],[293,289.5,290,289.6,289.6,291,292,302],-17,-27,1.35,1.6)]),
'A3':(1,[322,328,336,344,352,360,366],[
 ([1053,1054,1058,1060,1061,1058,1059],[1053,1060,1061.7,1063.5,1064,1066,1059],-22,-38,1.55,1.45),
 ([1065,1067,1071,1073,1066,1066,1067],[1065,1064.5,1066,1069,1069,1070,1067],17,30,1.5,1.5)]),
'B1':(0,[1107,1112,1115,1118,1121,1127,1130],[
 ([307,308,308,309,310,305,308],[307,306,307,308,309,309,308],-19,-29,1.55,1.45),
 ([312,313,313,313,314,315,316],[312,314,313.3,314,317,318,316],66,48,1.35,1.55)]),
'B3':(0,[1131,1134,1137,1140,1143,1145,1147],[
 ([319,320,320,322,324,326,327],[319,320,321,325,327,328,327],47,32,1.35,1.6)]),
'B4':(0,[1196,1200,1204,1208,1212,1216],[
 ([353,352,352,352,353,355],[353,347,348,347,347.4,355],34,43,1.6,1.6)]),
'C2':(0,[1213,1216,1218,1220,1224,1228,1229.8],[
 ([232,231,231,235,236,236,237],[232,233,235,235,236,237,237],-19,-34,1.45,1.45)]),
'C3':(1,[224,227,229,231,233,237,241,245],[
 ([1239,1236,1235,1239,1239,1239,1231,1232],[1239,1236,1234,1233,1232,1231.2,1231,1232],18,35,1.25,1.2),
 ([1245,1244,1245,1245,1246,1244,1240,1241],[1245,1240.3,1240,1238,1237,1242,1242,1241],-18,-26,1.3,1.4)]),
'C4':(1,[199,203,207,211,217,221,225,229,231],[
 ([1278,1277,1274,1272,1267,1265,1267,1269,1270],[1278,1275,1277,1278,1276,1273,1273,1274,1270],83,66,1.2,1.45)]),
'D1':(1,[232,236,240,246,251,256,258.5],[
 ([1271,1273,1275,1275,1277,1281,1283],[1271,1278,1280,1282,1281.3,1280,1283],56,47,1.35,1.55)]),
'D2':(1,[259,263,268,274,282,288,292],[
 ([1284,1286.5,1289,1291,1293,1294,1295],[1284,1289.5,1292,1293,1295,1296,1295],54,50,1.4,1.55)]),
}
BOX={'A1':(983,279,1038,310),'A3':(1047,322,1081,368),'B1':(1107,294,1130,329),'B3':(1131,310,1147,339),'B4':(1196,337,1217,367),'C2':(1213,227,1230,247),'C3':(1230,223,1260,249),'C4':(1259,198,1293,231),'D1':(1263,232,1294,260),'D2':(1277,259,1306,297)}
def field(axis, stations, params):
    along,cross=(Y,X) if axis else (X,Y)
    inner=np.clip(along,stations[0],stations[-1])
    out=np.zeros_like(X)
    endpoint=ease((along-stations[0])/min(4,stations[1]-stations[0]))*ease((stations[-1]-along)/min(5,stations[-1]-stations[-2]))
    for p0,p1,a0,a1,w0,w1 in params:
        p0=PchipInterpolator(stations,p0)(inner);p1=PchipInterpolator(stations,p1)(inner)
        def shade(p,w):return expit((cross-p)/w)
        middle=(p0+p1)*.5
        # Both masks share an outside location where their plane difference is annulled.
        near=ease((11-abs(cross-middle))/4)
        together=(a1*shade(p1,w1)-a0*shade(p0,w0))-(a1-a0)*shade(middle+5,2.7)
        out+=near*endpoint*together
    return np.clip(out,-53,43)
def main():
    orig,base_path,dest=sys.argv[1:];dest=Path(dest);dest.mkdir(exist_ok=False)
    ref=registered(orig);base=np.asarray(Image.open(base_path).convert('RGB'),float)
    fs={}
    for n,params in F.items():
        f=field(*params)
        l,t,r,b=BOX[n]
        bounds=ease((X-l)/2)*ease((r-X)/2)*ease((Y-t)/2)*ease((b-Y)/2)
        fs[n]=f*bounds
    changed_by=np.array([abs(v)>0.51 for v in fs.values()])
    assert len(fs)==10 and changed_by.sum(0).max()==1
    dst=np.asarray(asim(base+sum(fs.values())[...,None]));changed=np.any(dst!=base,axis=-1)
    assert np.all((changed[None,:,:]&changed_by).sum(axis=(1,2))>20)
    for l,t,r,b in [(1245,254,1263,289),(1038,290,1043,323),(1076,401,1096,414),(1220,348,1230,374),(1277,310,1298,349)]:
        assert not changed[t-175:b-175,l-876:r-876].any()
    asim(dst).save(dest/'SILUETAS_1017_ESTUDIO.png',optimize=True)
    red=dst.astype(float);red[changed]=red[changed]*.35+np.array([255,20,20])*.65
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1017 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    # Share the previous sheet renderer, but supply the candidate ID as label.
    paint=lambda path,boxes,z:sheet(path,images,boxes,z,labels)
    paint(dest/'SILUETAS_1017_PIE.jpg',[('PIE COMPLETO',876,175,1310,434)],1)
    paint(dest/'SILUETAS_1017_RECORTES.jpg',[(k,*BOX[k]) for k in F],3)
    probes={'A1':[(994,289),(1014,294),(1025,296)],'A3':[(1057,346),(1065,346),(1071,350)],'B1':[(1115,306),(1115,310),(1115,316)],'B3':[(1138,323),(1140,325),(1143,326)],'B4':[(1208,347),(1208,354),(1208,367)],'C2':[(1218,235),(1224,238),(1228,242)],'C3':[(1235,231),(1241,231),(1247,231)],'C4':[(1278,215),(1275,220),(1274,225)],'D1':[(1273,244),(1282,245),(1281,254)],'D2':[(1286,283),(1293,283),(1296,283)]}
    sm=[gaussian_filter(lum(a),1.2) for a in (ref,base,dst)]
    with (dest/'siluetas_1017.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1017'])
        for n,m in zip(F,changed_by):
            for x,y in probes[n]: w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in sm]])
if __name__=='__main__':main()
