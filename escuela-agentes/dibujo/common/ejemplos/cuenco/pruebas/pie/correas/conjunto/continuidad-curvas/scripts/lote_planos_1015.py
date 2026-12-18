"""Trial 1015: replace normal profiles over the old transition, anchored to their material planes."""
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
 labels=['ORIGINAL','992 - CONTROL','1015 - ESTUDIO','ROJO vs 992','SUPERPOSICION 50%']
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
# Each tuple defines along-axis stations, the lower/upper crossing coordinates, and a
# normal profile. Interior node positions are relative to the span; tone values can
# be scalars or sequences on the along-axis. End nodes come from 992 on each side.
# Replace low-frequency values in the interior, not an additive band over old edges.
P={
 'A1':(0,[990,996,1000,1004,1012],[281,281,282,282,282],[305,305,305,305,303],[(.21,151),(.45,[87,87,83,91,105]),(.64,[110,119,124,134,144]),(.81,[129,133,145,148,153])]),
 'A3':(1,[327,333,340,346,352,358,364],[1046,1048,1051,1054,1054,1056,1057],[1078,1079,1081,1082,1082,1083,1083],[(.25,[160,171,174,177,177,165,155]),(.52,[107,102,107,112,114,106,108]),(.68,[148,162,165,157,150,146,136]),(.86,[150,155,147,145,137,139,135])]),
 'A5':(0,[1059,1064,1068,1072,1076],[382,382,382,382,384],[400,400,400,400,400],[(.32,[110,117,112,112,118]),(.58,[104,106,96,98,118]),(.83,[155,162,159,153,146])]),
 'B1':(0,[1108,1112,1116,1119,1122],[299,299,300,301,302],[319,320,321,322,323],[(.18,[144,153,150,143,141]),(.48,[109,111,113,116,119]),(.71,[147,155,154,158,156]),(.87,[181,191,191,196,195])]),
 'B4':(0,[1191,1196,1202,1208,1213],[343,342,341,340,339],[366,366,365,364,363],[(.18,[113,114,115,113,112]),(.43,[148,158,162,159,159]),(.59,[163,164,166,153,145]),(.81,[139,130,131,129,130])]),
 'C2':(0,[1216,1220,1224,1228,1231],[227,227,228,229,230],[242,243,244,245,245],[(.25,[121,119,128,124,124]),(.49,[109,108,117,118,116]),(.70,[91,83,79,79,85]),(.85,[100,89,87,86,92])]),
 'C4':(1,[207,211,215,218,221,224],[1261,1261,1261,1261,1261,1261],[1285,1285,1284,1283,1282,1280],[(.36,[131,126,126,127,137,149]),(.58,[139,141,145,152,152,151]),(.73,[167,169,175,182,193,194]),(.88,[221,223,227,229,229,231])]),
 'D1':(1,[240,243,246,249,252,254],[1265,1266,1266,1267,1268,1268],[1291,1291,1292,1292,1292,1292],[(.24,[120,119,120,121,121,128]),(.44,[146,144,148,149,150,151]),(.60,[157,158,158,162,163,165]),(.79,[186,193,190,199,208,211]),(.91,[229,230,232,234,235,235])]),
 'D4':(0,[1248,1252,1258,1264,1269],[321,321,321,320,320],[339,338,337,336,335],[(.23,[133,134,132,128,130]),(.44,[138,153,157,154,153]),(.64,[172,177,175,180,164]),(.80,[174,176,174,177,167])]),
 'D5':(1,[271,273,275,278,281],[1264,1264,1264,1265,1265],[1275,1275,1275,1276,1276],[(.25,[180,184,184,183,187]),(.43,[177,182,181,180,183]),(.61,[158,161,160,157,158]),(.82,[139,141,140,140,141])])
}
KEYS={
'A1':[(996,290),(1000,296),(1004,300)],'A3':[(1060,346),(1066,346),(1070,346)],
'A5':[(1064,390),(1064,396),(1068,397)],'B1':[(1112,307),(1115,312),(1117,316)],
'B4':[(1196,350),(1202,354),(1206,358)],'C2':[(1220,234),(1224,237),(1228,239)],
'C4':[(1267,218),(1275,218),(1278,215)],'D1':[(1273,244),(1278,247),(1282,250)],
'D4':[(1252,331),(1258,330),(1264,328)],'D5':[(1266,275),(1269,275),(1272,275)]}
BOX={
'A1':(988,279,1017,316),'A3':(1047,326,1084,365),'A5':(1057,379,1079,408),
'B1':(1105,296,1125,326),'B4':(1189,338,1217,368),'C2':(1214,224,1234,248),
'C4':(1259,204,1286,226),'D1':(1263,237,1295,256),'D4':(1246,317,1272,346),'D5':(1258,267,1279,286)}
def normal(L, sm, axis, k, left, right, nodes):
    along,cross=(X,Y) if axis==0 else (Y,X)
    lo=pchip(k,left,along);hi=pchip(k,right,along)
    def sample(c):
        return map_coordinates(sm,(c-175,X-876) if axis==0 else (Y-175,c-876),order=1)
    # Continuous one-dimensional section with flat derivatives at the join between spans.
    t=np.clip((cross-lo)/(hi-lo),0,1)
    ps=[0.,*[p for p,v in nodes],1.]
    vs=[sample(lo),*[pchip(k,v,along) if isinstance(v,list) else v for _,v in nodes],sample(hi)]
    target=np.zeros_like(L)
    for i,(l,h) in enumerate(zip(ps,ps[1:])):
        seg=(t>=l)&((t<=h) if i==len(ps)-2 else (t<h))
        ease_t=ease((t-l)/(h-l))
        target+=seg*((1-ease_t)*vs[i]+ease_t*vs[i+1])
    jaw=ease(t/0.11)*ease((1-t)/0.11)
    span=ease((along-k[0])/((k[1]-k[0])*1.15))*ease((k[-1]-along)/((k[-1]-k[-2])*1.15))
    # Retain most fine-grain details, but attenuate the phase of the old edge within the replacement.
    return (target-sm-.72*(L-sm))*jaw*span
def main():
    q=argparse.ArgumentParser()
    for arg in ('reference','base','out'):q.add_argument(arg)
    arg=q.parse_args()
    ref=registered(arg.reference);base=np.asarray(Image.open(arg.base).convert('RGB'),float);assert base.shape==ref.shape
    L=lum(base);sm=gaussian_filter(L,.85)
    f={key:normal(L,sm,*cfg) for key,cfg in P.items()}
    masks=np.stack([z!=0 for z in f.values()])
    assert len(f)==10 and masks.sum(0).max()==1
    study=np.uint8(np.clip(np.rint(base+sum(f.values())[...,None]),0,255)); changed=np.any(study!=base,axis=-1)
    for x0,y0,x1,y1 in [(1245,255,1263,289),(1021,288,1042,323),(1076,401,1096,414),(1215,345,1230,374),(1263,224,1281,230),(1273,318,1298,349)]:
        assert not changed[y0-175:y1-175,x0-876:x1-876].any(),(x0,y0)
    out=Path(arg.out);out.mkdir(parents=True,exist_ok=False)
    mark=study.astype(float);mark[changed]=.35*mark[changed]+.65*np.array([255,20,20])
    asim(study).save(out/'PLANOS_1015_ESTUDIO.png',optimize=True)
    panels(out/'PLANOS_1015_PIE.jpg',ref,base,study,mark,[('PIE - escala comun',876,175,1310,434)],1)
    panels(out/'PLANOS_1015_RECORTES.jpg',ref,base,study,mark,[(k,*BOX[k]) for k in f],3)
    with (out/'planos_1015.csv').open('w',newline='') as h:
        w=csv.writer(h);w.writerow(['id','changed_pixels','x','y','ref_Y','base_Y','study_Y'])
        imgs=[gaussian_filter(lum(i),1.2) for i in (ref,base,study)]
        for k,pts in KEYS.items():
            n=int((changed&(f[k]!=0)).sum());assert n>10,(k,n)
            for x,y in pts:w.writerow([k,n,x,y,*[round(float(z[y-175,x-876]),1) for z in imgs]])
    print('changed',int(changed.sum()))
if __name__=='__main__':main()
