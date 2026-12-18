"""One joint trial. Compact 2D displacements and tonal corrections on retained 992."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates, gaussian_filter
from lote_planos_1015 import X,Y,registered,asim,lum

# bounds x0,y0,x1,y1; anchors x,y,dx,dy,dL. No original pixels are painted into the study.
PATCH={
'A1':((985,278,1031,308),[(991,290,0,-1,0),(1004,290,0,-5,-9),(1017,291,0,-5,-7),(1025,293,0,-2,-3),(1006,304,0,0,0)]),
'A3':((1048,325,1080,366),[(1061,334,4,0,-7),(1064,346,4,0,-8),(1064,352,3,0,-7),(1057,347,0,0,22),(1071,347,0,0,9),(1065,359,1,0,-3)]),
'B1':((1099,296,1127,325),[(1109,305,0,0,17),(1114,310,0,0,-14),(1115,316,0,0,-18),(1120,318,0,0,-12),(1123,307,0,0,10)]),
'B2':((1143,270,1184,313),[(1152,281,0,0,-12),(1166,281,0,0,-17),(1166,287,0,0,-13),(1166,295,0,0,-15),(1176,301,0,0,-14),(1177,277,0,0,-10)]),
'B4':((1188,340,1221,377),[(1196,352,0,-2,7),(1203,353,0,-3,10),(1208,348,0,0,8),(1206,365,0,0,-32),(1213,367,0,0,-41),(1212,372,0,0,-24)]),
'C2':((1214,224,1232,248),[(1220,231,0,0,6),(1220,238,0,0,-16),(1226,237,0,0,-16),(1227,242,0,0,-12),(1230,242,0,0,0)]),
'C3':((1232,219,1261,251),[(1238,227,-3,0,17),(1236,232,-4,0,25),(1234,237,-4,0,25),(1240,243,-1,0,10),(1243,232,0,0,-19),(1246,239,0,0,-14),(1252,243,0,0,-9)]),
'C4':((1259,199,1290,232),[(1278,208,3,0,0),(1278,214,5,0,0),(1276,219,5,0,-1),(1273,225,2,0,0),(1285,216,0,0,0),(1266,218,2,0,-14)]),
'D1':((1263,233,1298,259),[(1280,239,4,0,-6),(1281,245,5,0,-7),(1281,252,4,0,0),(1280,256,1,0,0),(1272,246,0,0,1),(1293,246,0,0,0)]),
'D2':((1276,261,1305,299),[(1292,266,3,0,0),(1294,273,3,0,0),(1295,282,3,0,-5),(1297,290,1.5,0,0),(1281,280,0,0,-30),(1289,283,0,0,-18),(1281,291,0,0,-31),(1296,295,0,0,0)]),
}
def patch(bounds, samples):
    x0,y0,x1,y1=bounds
    rx=(x1-x0)*.43; ry=(y1-y0)*.44
    samples=np.array(samples,float)
    def kernel(x,y):
        dist=np.hypot((x[...,None]-samples[:,0])/rx,(y[...,None]-samples[:,1])/ry)
        return np.maximum(1-dist,0)**4*(1+4*dist)
    coef=np.linalg.solve(kernel(samples[:,0],samples[:,1])+.04*np.eye(len(samples)), samples[:,2:])
    xx=np.clip((X-x0)/(x1-x0),0,1); yy=np.clip((Y-y0)/(y1-y0),0,1)
    # Continuous with zero derivative at the window boundary; avoid rectangular joins.
    taper=np.sin(np.pi*xx)**2*np.sin(np.pi*yy)**2
    taps=taper[(samples[:,1]-175).astype(int),(samples[:,0]-876).astype(int)]
    vals=(kernel(X,Y)@(coef/np.maximum(taps,.18)[:,None]))*taper[...,None]
    return np.clip(vals,[-6,-6,-45],[6,6,40])
def sheet(path, images, boxes, zoom):
    width=max(b[3]-b[1] for b in boxes)*zoom+4
    height=sum((b[4]-b[2])*zoom+17 for b in boxes)+24
    c=Image.new('RGB',(width*5,height),'#eee6da')
    d=ImageDraw.Draw(c)
    for i,n in enumerate(['ORIGINAL','992 RETENIDA','1016 ESTUDIO','CAMBIOS ROJOS','SUPERPOSICION 50%']):
        d.text((width*i+3,4),n,fill='#302219')
    at=24
    for name,l,t,r,b in boxes:
        d.text((3,at),name,fill='#302219');at+=17
        for i,v in enumerate(images):
            im=asim(v[t-175:b-175,l-876:r-876]).resize(((r-l)*zoom,(b-t)*zoom),Image.Resampling.NEAREST)
            c.paste(im,(i*width,at))
        at+=(b-t)*zoom
    c.save(path,quality=87,optimize=True)
def main():
    orig,base_path,out=sys.argv[1:]
    out=Path(out);out.mkdir(exist_ok=False)
    ref=registered(orig); base=np.asarray(Image.open(base_path).convert('RGB'),float)
    fields={n:patch(*v) for n,v in PATCH.items()}
    active=np.array([np.max(abs(v),axis=-1)>.00001 for v in fields.values()])
    assert len(fields)==10 and active.sum(axis=0).max()==1
    dx,dy,dl=sum(fields.values()).transpose(2,0,1)
    coords=Y-175-dy,X-876-dx
    dst=np.stack([map_coordinates(base[:,:,k],coords,order=1)+dl for k in range(3)],axis=-1)
    dst=np.asarray(asim(dst))
    changed=np.any(dst!=base,axis=-1)
    assert np.all((changed[None,:,:]&active).sum(axis=(1,2))>20)
    for l,t,r,b in [(1245,255,1263,289),(1032,290,1042,323),(1076,401,1096,414),(1222,345,1230,374),(1277,310,1298,349)]:
        assert not changed[t-175:b-175,l-876:r-876].any(), (l,t,r,b)
    asim(dst).save(out/'SUPERFICIES_1016_ESTUDIO.png',optimize=True)
    red=dst.astype(float);red[changed]=red[changed]*.35+np.array([255,20,20])*.65
    images=[ref,base,dst,red,(ref+dst)*.5]
    sheet(out/'SUPERFICIES_1016_PIE.jpg',images,[('PIE COMPLETO',876,175,1310,434)],1)
    sheet(out/'SUPERFICIES_1016_RECORTES.jpg',images,[(k,*v[0]) for k,v in PATCH.items()],3)
    probes={'A1':[(996,290),(1014,294),(1018,301)],'A3':[(1057,346),(1065,346),(1071,350)],'B1':[(1115,306),(1115,310),(1115,316)],'B2':[(1166,281),(1166,287),(1166,293)],'B4':[(1208,347),(1208,354),(1208,367)],'C2':[(1220,235),(1224,238),(1228,242)],'C3':[(1235,231),(1241,231),(1247,231)],'C4':[(1278,215),(1275,220),(1274,225)],'D1':[(1273,244),(1282,245),(1281,254)],'D2':[(1280,283),(1286,283),(1290,283),(1296,283)]}
    sm=[gaussian_filter(lum(a),1.2) for a in (ref,base,dst)]
    with (out/'superficies_1016.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['id','pixels','x','y','ref','992','1016'])
        for n,m in zip(PATCH,active):
            for x,y in probes[n]:
                w.writerow([n,int((m&changed).sum()),x,y,*[round(float(a[y-175,x-876]),1) for a in sm]])
if __name__=='__main__':main()
