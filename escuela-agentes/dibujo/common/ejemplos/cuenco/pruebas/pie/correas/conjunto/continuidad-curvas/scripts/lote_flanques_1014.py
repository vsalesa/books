"""Trial 1014: new bounded contact reconstructions on 992 and separate edge controls."""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import PchipInterpolator

Y,X=np.indices((259,434),dtype=float)
Y+=175;X+=876
def ease(a):
 t=np.clip(a,0,1);return t*t*(3-2*t)
def pchip(k,v,z):
 return PchipInterpolator(k,v)(np.clip(z,k[0],k[-1]))
def alpha(along,cross,k,center,extent):
 u=(cross-pchip(k,center,along))/pchip(k,extent,along)
 span=np.minimum(ease((along-k[0])/((k[1]-k[0])*0.9)),ease((k[-1]-along)/((k[-1]-k[-2])*0.9)))
 return np.maximum(0,(1-u*u))**2*span
def lum(a):return a@[.2126,.7152,.0722]
def transport(a,axis,along,cross,ks,cs,ws,ds):
 f=alpha(along,cross,ks,cs,ws)
 delta=pchip(ks,ds,along)*(f>0)
 moved=map_coordinates(a, (Y-175-delta if axis==0 else Y-175,X-876-delta if axis==1 else X-876),order=1)
 return np.clip(moved-a,-47,47)*f
def registered(path):
 v=np.asarray(Image.open(path).convert('RGB'),float);y=Y-175;x=X-876
 c=(237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y)
 return np.stack([map_coordinates(v[:,:,k],c,order=1) for k in range(3)],-1)
def asim(v):return Image.fromarray(np.uint8(np.clip(np.rint(v),0,255)))
def panels(outs,ref,base,after,mark,boxes,zoom):
 ims=[ref,base,after,mark,(ref+after)*.5]
 labels=['ORIGINAL','992 - CONTROL','1014 - ESTUDIO','ROJO vs 992','SUPERPOSICION 50%']
 sizes=[((x1-x0)*zoom,(y1-y0)*zoom) for (_,x0,y0,x1,y1) in boxes]
 w=max(x for x,y in sizes);h=sum(y+16 for x,y in sizes)
 out=Image.new('RGB',(5*(w+4),h+23),'#eee6da');d=ImageDraw.Draw(out)
 for i,lab in enumerate(labels):d.text((i*(w+4)+2,5),lab,fill='#28201e')
 y0=23
 for (name,l,t,r,b),(ww,hh) in zip(boxes,sizes):
  d.text((3,y0),name,fill='#28201e');y0+=16
  for i,arr in enumerate(ims):out.paste(asim(arr[t-175:b-175,l-876:r-876]).resize((ww,hh),Image.Resampling.NEAREST),(i*(w+4),y0))
  y0+=hh
 out.save(outs,quality=86,optimize=True)
# Compact cubic fields along measured centers. Deltas are luma units, not copied from the original raster.
# Each profile's sign can differ on the two sides of the physical join.
def ribbon(along,cross,k,center,extent,delta):
    u=(cross-pchip(k,center,along))/pchip(k,extent,along)
    alongmask=np.minimum(ease((along-k[0])/((k[1]-k[0])*0.9)),ease((k[-1]-along)/((k[-1]-k[-2])*0.9)))
    vals=PchipInterpolator([-1,-.60,-.28,0,.30,.62,1],delta)(np.clip(u,-1,1))
    return np.where(abs(u)<1,vals*alongmask,0)
def main():
    q=argparse.ArgumentParser()
    for arg in ('reference','base','out'):q.add_argument(arg)
    arg=q.parse_args()
    ref=registered(arg.reference);base=np.asarray(Image.open(arg.base).convert('RGB'),float); assert base.shape==ref.shape
    L=lum(base)
    f={}
    f['A1']=ribbon(X,Y,[988,994,1000,1005,1010],[297,295,294,295,297],[9,9,10,9,8],[0,-25,-49,-66,-49,-16,0])
    f['A3']=ribbon(Y,X,[328,333,338,342,345],[1063,1063,1065,1066,1066],[10,10,13,13,13],[0,38,19,-13,20,24,0])
    f['B1']=ribbon(X,Y,[1100,1104,1107,1111,1114],[308,307,306.8,306,305],[7,7,7,6,6],[0,18,37,44,28,5,0])
    B=transport(L,0,X,Y,[1133,1138,1144,1150,1156],[319,322,325,328,333],[7,8,7,7,6],[0,.6,2.,1.4,0])
    gate=alpha(X,Y,[1133,1138,1144,1150,1156],[319,322,325,328,333],[7,8,7,7,6])
    f['B3']=B+gate*np.clip(gaussian_filter(L,2.4)-L,-13,13)*.75
    gate=alpha(X,Y,[1146,1151,1157,1164,1171],[181,183,186,189,193],[6,7,7,8,7])
    f['C1']=gate*np.clip(gaussian_filter(L,2.7)-L,-20,20)*.87
    f['C3']=ribbon(Y,X,[225,229,232,235,239],[1237,1237,1236,1235,1232],[6,8,8,8,5],[0,-26,20,60,29,-5,0])
    f['C4']=ribbon(Y,X,[207,212,217,220,224],[1273.5,1273,1271.6,1269.5,1267],[6.5,6.6,7.8,8,6.5],[0,-6,-27,-60,-58,-31,0])
    f['D1']=ribbon(Y,X,[239,243,247,251,254],[1276.2,1277.3,1278.5,1280,1283],[7,8,8,8,6],[0,0,-12,-32,-53,-31,0])
    f['D2']=transport(L,1,Y,X,[260,264,271,282,292],[1287,1288,1290,1293,1295],[8,8,9,9,8],[0,3.8,3.1,2.7,0])
    f['D3']=ribbon(Y,X,[298,302,305,308,311],[1275.5,1275.8,1275.7,1275,1274],[4.5,5,5,4.7,4.4],[0,7,12,4,-13,-7,0])
    masks=np.stack([z!=0 for z in f.values()])
    assert len(f)==10 and masks.sum(0).max()==1
    study=np.uint8(np.clip(np.rint(base+sum(f.values())[...,None]),0,255)); changed=np.any(study!=base,axis=-1)
    for x0,y0,x1,y1 in [(1245,257,1267,285),(1021,289,1042,323),(1047,346,1075,362),(1189,345,1230,374),(1280,217,1300,229),(1273,318,1298,349)]:
        assert not changed[y0-175:y1-175,x0-876:x1-876].any(),(x0,y0)
    out=Path(arg.out);out.mkdir(parents=True,exist_ok=False)
    controls={
      'A1':[(999,294),(1006,295),(998,300)], 'A3':[(1058,340),(1062,332),(1068,332)],
      'B1':[(1105,307),(1111,309),(1104,305)], 'B3':[(1138,322),(1144,325),(1150,329)],
      'C1':[(1154,183),(1156,186),(1164,189)], 'C3':[(1233,228),(1237,231),(1235,234)],
      'C4':[(1272,214),(1276,214),(1272,218)], 'D1':[(1277,244),(1278,250),(1280,250)],
      'D2':[(1288,265),(1291,274),(1293,284)], 'D3':[(1273,304),(1276,304),(1279,305)]}
    boxes={'A1':(987,285,1011,314),'A3':(1048,326,1082,347),'B1':(1099,294,1119,320),'B3':(1130,309,1162,346),'C1':(1145,175,1174,205),'C3':(1228,222,1248,241),'C4':(1259,204,1286,225),'D1':(1259,235,1291,255),'D2':(1281,257,1305,296),'D3':(1267,293,1284,313)}
    mark=study.astype(float); mark[changed]=.35*mark[changed]+.65*np.array([255,20,20])
    asim(study).save(out/'FLANCOS_1014_ESTUDIO.png',optimize=True)
    panels(out/'FLANCOS_1014_PIE.jpg',ref,base,study,mark,[('PIE - escala comun',876,175,1310,434)],1)
    panels(out/'FLANCOS_1014_RECORTES.jpg',ref,base,study,mark,[(k,*boxes[k]) for k in f],3)
    with (out/'flancos_1014.csv').open('w',newline='') as h:
        w=csv.writer(h);w.writerow(['id','changed_pixels','x','y','ref_Y','base_Y','study_Y'])
        imgs=[gaussian_filter(lum(i),1.2) for i in (ref,base,study)]
        for k,pts in controls.items():
            n=int((changed&(f[k]!=0)).sum());assert n>10,(k,n)
            for x,y in pts:w.writerow([k,n,x,y,*[round(float(z[y-175,x-876]),1) for z in imgs]])
    print('changed',int(changed.sum()))
if __name__=='__main__':main()
