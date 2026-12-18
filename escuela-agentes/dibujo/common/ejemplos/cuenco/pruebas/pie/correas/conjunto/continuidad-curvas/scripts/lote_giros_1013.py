"""One trial, 1013. Bounded contact fields and B2/C4 phase-only edge transport."""
import argparse,csv
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.interpolate import PchipInterpolator

Y,X=np.indices((259,434),dtype=float)
Y+=175;X+=876
# Along coordinate bounds, center against it, cross-scale, gain cap; no masks from discarded trials.
FIELDS={
'A1':(X,Y,[1009,1018,1025,1033,1039],[298,298,299,301,302],[11,11,12,12,11], .69,56),
'A3':(Y,X,[342,348,354,360],[1062,1064,1064,1067],[13,15,14,12], .66,64),
'A5':(X,Y,[1057,1062,1068,1073.9],[393.5,393,393.3,392],[8.9,9,9.3,8.5], .72,63),
'B1':(X,Y,[1107,1112,1118,1122,1127],[316,316,316.5,317,317],[4.4,4.7,4.8,4.7,4.8], .74,38),
'B4':(X,Y,[1192,1198,1205,1212,1216],[354,353.6,352.5,350.5,350],[5.3,6,6.1,5.7,5.2], .67,59),
'C2':(X,Y,[1204,1208,1213,1218,1220],[232.5,233,235,237,237],[3.6,4.3,4.7,4.2,3.8], .64,60),
'C3':(Y,X,[230,233,237,241,244],[1241,1243,1244,1245,1248],[10,10,9,8,5], .72,45),
'D4':(X,Y,[1245,1251,1257,1265,1271.9],[336,335,334.5,332.7,332],[5,6.1,6.2,5.4,4], .72,40),
}
SAMPLES={
'A1':[(1032,294),(1032,303),(1032,309)], 'A3':[(1057,348),(1063,348),(1068,348)],
'A5':[(1066,394),(1070,394),(1068,400)], 'B1':[(1116,314),(1118,315),(1120,314)],
'B2':[(1154,283),(1162,288),(1174,292)], 'B4':[(1198,352),(1204,351),(1209,351)],
'C2':[(1210,232),(1214,235),(1218,237)], 'C3':[(1239,237),(1245,237),(1248,237)],
'C4':[(1267,224),(1270,225),(1273,225)], 'D4':[(1254,335),(1260,334),(1266,332)]}
BOX={
'A1':(1006,284,1042,317),'A3':(1047,337,1083,362),'A5':(1056,380,1077,407),
'B1':(1104,299,1130,329),'B2':(1145,272,1186,306),'B4':(1190,338,1220,367),
'C2':(1201,221,1224,245),'C3':(1230,227,1256,248),'C4':(1260,212,1285,233),'D4':(1242,319,1277,349)}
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
 labels=['ORIGINAL','992 - CONTROL','1013 - ESTUDIO','ROJO vs 992','SUPERPOSICION 50%']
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
def main():
 p=argparse.ArgumentParser()
 for n in ('reference','base','out'): p.add_argument(n)
 p=p.parse_args()
 ref=registered(p.reference);a=np.asarray(Image.open(p.base).convert('RGB'),float);assert a.shape==ref.shape
 out=Path(p.out);out.mkdir(parents=True,exist_ok=False)
 baseL=lum(a)
 # Use only the smooth luminance difference. The base keeps its chroma and fine detail.
 raw=gaussian_filter(lum(ref)-baseL,(2.2,2.2))
 f={k:alpha(*spec[:5])*np.clip(raw,-spec[6],spec[6])*spec[5] for k,spec in FIELDS.items()}
 f['B2']=transport(baseL,0,X,Y,[1148,1152,1160,1168,1176,1181],[282,283,287,290,294,298],[6,7,7,7,7,6],[0,-1.0,.3,.6,1.8,0])
 f['C4']=transport(baseL,1,Y,X,[217,221,224,227,231],[1266,1266,1267,1268,1268],[7,10,12,10,7],[0,2.8,5.7,4.2,0])
 masks=np.stack([z!=0 for z in f.values()])
 assert len(f)==10 and masks.sum(0).max()==1
 study=np.clip(np.rint(a+sum(f.values())[...,None]),0,255)
 changed=np.any(study!=a,axis=-1)
 m=study.copy();m[changed]=.35*m[changed]+.65*np.array([255,20,20])
 asim(study).save(out/'GIROS_1013_ESTUDIO.png',optimize=True)
 panels(out/'GIROS_1013_PIE.jpg',ref,a,study,m,[('PIE - camara y escala comunes',876,175,1310,434)],1)
 panels(out/'GIROS_1013_RECORTES.jpg',ref,a,study,m,[(k,*BOX[k]) for k in SAMPLES],3)
 with (out/'giros_1013.csv').open('w',newline='') as h:
  w=csv.writer(h);w.writerow(['id','changed_pixels','x','y','ref_Y','base_Y','study_Y'])
  smoke=[gaussian_filter(lum(t),1.2) for t in (ref,a,study)]
  for i,k in enumerate(SAMPLES):
   n=int((changed&(f[k]!=0)).sum());assert n>10,(k,n)
   for x,y in SAMPLES[k]:
    w.writerow([k,n,x,y,*[round(float(z[y-175,x-876]),1) for z in smoke]])
 print('changed',int(changed.sum()))
if __name__=='__main__':main()
