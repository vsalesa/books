"""One ten-edit study: region ownership masks and separate material-plane tones."""
import sys,csv
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
from lote_planos_1015 import registered,asim,lum,X,Y
from lote_siluetas_1017 import sheet

# Polygon vertices at registered scale, target luma at center, gradient per x/y,
# color donor coordinate in retained 992, blend/feather. Reference is not a paint input.
plan={
'A1':[([(991,288),(1003,288),(1017,289),(1027,290),(1030,294),(1024,297),(1010,296),(997,296),(990,294)],119,0,-.8,(1002,305),.76,.85)],
'A3':[([(1053,329),(1058,329),(1060,335),(1062,342),(1063,350),(1064,358),(1061,362),(1058,356),(1054,348),(1052,339)],177,1.1,.4,(1052,343),.69,.95)],
'A5':[([(1061,389),(1064,388),(1073,388),(1077,391),(1078,395),(1072,397),(1066,395),(1060,393)],113,-1.7,-.6,(1058,382),.70,1.0), ([(1060,396),(1066,396),(1073,397),(1077,399),(1077,402),(1069,404),(1063,403),(1059,401)],169,-.1,.5,(1057,398),.66,.85)],
'B1':[([(1108,298),(1112,298),(1120,301),(1128,303),(1128,308),(1122,308),(1117,306),(1113,305),(1109,305)],159,.1,-.15,(1110,303),.71,1.0)],
'B4':[([(1195,349),(1201,347),(1207,347),(1211,346),(1215,347),(1215,352),(1210,356),(1207,357),(1205,356),(1200,356),(1197,357)],158,1.0,.2,(1202,355),.70,.95)],
'C2':[([(1215,239),(1219,240),(1224,241),(1229,241),(1231,243),(1228,247),(1223,247),(1220,245),(1217,246),(1215,243)],106,-1.3,1.7,(1221,237),.68,.7)],
'C3':[([(1232,227),(1236,224),(1239,225),(1240,228),(1237,231),(1237,235),(1234,237),(1230,235),(1230,232)],160,-.2,1.0,(1238,239),.74,.82), ([(1244,229),(1249,228),(1253,230),(1253,234),(1249,236),(1245,237),(1243,234)],126,0.4,-.9,(1251,235),.58,.85)],
'C4':[([(1263,203),(1275,202),(1277,207),(1278,212),(1277,216),(1275,220),(1273,225),(1274,229),(1269,230),(1266,225),(1265,220),(1263,215)],153,.9,-1.1,(1265,213),.83,.9)],
'D1':[([(1274,234),(1277,235),(1279,239),(1281,242),(1282,245),(1282,249),(1280,253),(1280,256),(1277,255),(1277,251),(1276,246),(1274,241)],164,2.4,-1.0,(1273,242),.75,.95)],
'D4':[([(1248,334),(1252,332),(1256,331),(1260,330),(1264,329),(1267,330),(1266,336),(1263,338),(1257,339),(1252,339),(1249,338)],172,.7,-.45,(1250,335),.65,.9), ([(1250,346),(1254,345),(1259,345),(1263,344),(1266,345),(1267,350),(1263,353),(1259,354),(1253,354),(1250,351)],142,1.2,-2.1,(1254,343),.72,1.0)],
}
def mask(points,s):
    w,h=X.shape[1],X.shape[0]
    p=Image.new('L',(w*3,h*3))
    ImageDraw.Draw(p).polygon([((x-876)*3,(y-175)*3) for x,y in points],fill=255)
    a=np.asarray(p.resize((w,h),Image.Resampling.BOX),float)/255
    smooth=gaussian_filter(a,s);smooth[smooth<.015]=0
    return smooth
def main():
    orig,base_path,dest=sys.argv[1:];dest=Path(dest);dest.mkdir(exist_ok=False)
    base=np.array(Image.open(base_path).convert('RGB'),float);ref=registered(orig)
    L=lum(base); lo=gaussian_filter(L,1.05); hi=np.clip(L-lo,-11,11)
    assert len(plan)==10
    results={}
    boxes={}
    for n,ss in plan.items():
        changes=np.zeros_like(base)
        ps=[]
        for points,v,dx,dy,(x,y),blend,blur in ss:
            a=mask(points,blur)*blend
            raw=np.median(base[y-177:y-172,x-878:x-873],axis=(0,1))
            ch=raw-lum(raw)
            mid=np.mean(points,axis=0)
            tone=v+dx*(X-mid[0])+dy*(Y-mid[1])+hi
            paint=tone[...,None]+ch
            changes+=a[...,None]*(paint-base)
            ps.extend(points)
        results[n]=changes
        ps=np.array(ps);l,t=ps.min(0)-5;r,b=ps.max(0)+6
        boxes[n]=(n,l,t,r,b)
    active=np.array([np.max(abs(v),axis=-1)>.55 for v in results.values()])
    assert active.sum(0).max()==1
    dst=np.asarray(asim(base+sum(results.values())));changes=np.any(dst!=base,axis=-1)
    assert np.all((changes[None,:,:]&active).sum(axis=(1,2))>20)
    for l,t,r,b in [(1284,205,1296,228),(1291,239,1302,256),(1245,258,1263,286),(1219,353,1230,373),(1269,345,1293,361),(1034,287,1044,320)]:
        assert not changes[t-175:b-175,l-876:r-876].any(),(l,t,r,b)
    asim(dst).save(dest/'PLANOS_1018_ESTUDIO.png',optimize=True)
    red=dst.astype(float);red[changes]=red[changes]*.35+np.array([255,20,20])*.65
    images=[ref,base,dst,red,(ref+dst)*.5]
    labels=['ORIGINAL','992 RETENIDA','1018 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']
    sheet(dest/'PLANOS_1018_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1,labels)
    sheet(dest/'PLANOS_1018_RECORTES.jpg',images,[boxes[n] for n in plan],3,labels)
    key={'A1':[(994,292),(1018,293),(1026,294)],'A3':[(1058,342),(1059,350),(1062,358)],'A5':[(1068,390),(1072,390),(1072,400)],'B1':[(1116,302),(1120,305),(1126,304)],'B4':[(1204,351),(1208,351),(1212,351)],'C2':[(1217,243),(1223,244),(1228,244)],'C3':[(1235,231),(1234,233),(1247,233)],'C4':[(1267,214),(1269,217),(1270,222)],'D1':[(1278,242),(1279,246),(1279,250)],'D4':[(1253,335),(1253,349),(1261,349)]}
    sm=[gaussian_filter(lum(v),1.2) for v in (ref,base,dst)]
    with (dest/'planos_1018.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['id','pixels','x','y','ref','992','1018'])
        for n,m in zip(plan,active):
            for x,y in key[n]:w.writerow([n,int((m&changes).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in sm]])
if __name__=='__main__':main()
