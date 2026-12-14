"""Reproducible tonal studies, retaining the 618 silhouette and grain."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt, gaussian_filter
# Use an optional intermediate produced by the same preceding script, for fast iteration.
if len(sys.argv)>2 and sys.argv[1]!='--cached-base':
    up=Path(sys.argv.pop(11))
    g={'__file__':str(up.resolve()),'__name__':'__main__'}
    exec(up.read_text().split(chr(10)+'variants={}')[0],g)
    prev618=np.uint8(np.clip(np.rint(g['prev612'].astype(float)+(1.24*g['lift']*g['fade']+.95*g['local'])[...,None]),0,255))
    raw,original,xk,uy,ly=prev618,np.asarray(g['aligned']),g['xk'],g['upper_y'],g['lower_y']
else:
    with np.load(sys.argv[2]) as d:
        raw,original,xk,uy,ly=[d[k] for k in ('rgb','ref','xk','upper_y','lower_y')]
box=(876,175,1310,434)
rgb=np.array(Image.fromarray(raw).crop(box))
ref=Image.fromarray(original).crop(box)
base=Image.fromarray(rgb)
Y,X=np.indices((rgb.shape[0],rgb.shape[1]),dtype=float);X+=box[0];Y+=box[1]
v=rgb @ np.array([.213,.715,.072])
def smooth(f):
    f=np.clip(f,0,1); return f*f*(3-2*f)
def poly(pts,feather=2.2):
    m=Image.new('1',base.size)
    ImageDraw.Draw(m).polygon([(x-box[0],y-box[1]) for x,y in pts],fill=1)
    return smooth(distance_transform_edt(np.asarray(m))/feather)
# The rear shelf, stitch rim and entire side are distinct material planes.
# Geometry was located on 618; the original is used only for comparison.
upper=np.interp(X,xk,uy); lower=np.interp(X,xk,ly)
front_top=poly([(883,381),(899,373),(914,386),(935,386),(959,391),(983,391),(1000,389),(1017,386),(1034,384),(1054,379),(1071,378),(1090,374),(1102,373),(1098,390),(1057,411),(1020,423),(918,428),(885,404)],3)
rear_top=poly([(1099,373),(1126,359),(1156,343),(1175,333),(1188,334),(1205,322),(1223,320),(1242,319),(1254,317),(1267,313),(1281,309),(1290,316),(1292,331),(1200,375),(1100,402)],3)
shelf=np.maximum(front_top,rear_top)*smooth((upper-.45-Y)/1.3)
wall=(X>=887)*(X<=1292)*smooth((Y-upper+.45)/1.05)*smooth((lower+1.6-Y)/1.65)*smooth((X-887)/6)*smooth((1292-X)/4)
t=np.clip((Y-upper)/np.maximum(1,lower-upper),0,1)
a=poly([(929,313),(950,300),(978,288),(1007,273),(1027,264),(1044,260),(1062,265),(1076,277),(1084,297),(1094,323),(1101,342),(1106,358),(1105,372),(1093,376),(1081,379),(1068,379),(1057,379),(1057,353),(1054,331),(1052,307),(1041,302),(1019,301),(993,302),(969,307),(946,313),(928,319)],3)
b=poly([(1088,285),(1112,285),(1131,290),(1152,299),(1171,311),(1182,325),(1187,340),(1183,344),(1175,339),(1167,329),(1156,322),(1141,316),(1125,311),(1106,309),(1096,309)],2.8)
d=poly([(1263,216),(1268,225),(1274,247),(1282,265),(1285,278),(1289,293),(1289,304),(1286,313),(1276,321),(1257,327),(1240,329),(1237,323),(1247,311),(1255,300),(1261,285),(1265,270),(1266,254),(1263,235)],3)
c=poly([(1121,175),(1158,175),(1171,181),(1198,186),(1224,193),(1237,197),(1233,208),(1223,215),(1197,211),(1174,207),(1151,201),(1130,193),(1119,186)],3)
allleather=np.maximum.reduce((a,b,c,d))
wall*=1-allleather
shelf*=1-allleather
# Brightness curves keep small local value differences (thread, leather grain),
# and use the explicitly defined geometry for masking instead of pixel tone.
def lift(lo,hi):
    return np.clip((hi-v)*lo,0,72)
def spot(x,y,sx,sy):
    return np.exp(-.5*((X-x)/sx)**2-.5*((Y-y)/sy)**2)
def paint(parts,method=0):
    ws,ss,as_,bs,cs,ds=parts
    # Carry light from the cut wall over the shelf; keep a narrow seam and seat.
    # Broken variations in exposure keep the side from becoming a pale ribbon.
    low=15*smooth((t-.73)/.34)
    field=4*np.sin(X*.113+Y*.037)+2.5*np.sin(X*.37)
    sole=ws*wall*(lift(.81,188)+field-low)
    seat=9*spot(1046,388,26,4)+9*spot(1192,338,22,4)
    ledge=ss*shelf*(lift(.82,183)-seat)
    lea=lift(.75,159)
    surf=(9*spot(1041,277,19,17)-9*spot(1097,366,7,18)+7*spot(1084,346,10,12))
    rear=(7*spot(1267,300,9,14)-8*spot(1286,289,6,16))
    straps=as_*a*(lea+surf)+bs*b*(lea-4+7*spot(1130,300,17,9))+cs*c*(lea-3)+ds*d*(lea+rear)
    if method in (2,3):
        # Keep half the original tonal variation in dark leather instead of
        # collapsing the shadows to an almost constant final value.
        a2=a*(19+.42*lift(.75,159)+1.4*surf)
        b2=b*(10+.52*lift(.75,159)+9*spot(1132,297,18,8))
        c2=c*(10+.59*lift(.75,159))
        d2=d*(30+.28*lift(.75,159)+1.35*rear)
        hpass=np.clip(v-gaussian_filter(v,1.35),-13,13)
        straps=a2+b2+c2+d2+.28*allleather*hpass
        # Keep the shaded contact, but do not inherit an equally dark base from
        # front to back. Preserve individual high-frequency fibers in the wall.
        extension=np.interp(X,xk,[0,.4,1.1,1.9,2.4,2.8,3.0,2.6,2.2,1.6,1,1.1,1.15,.85,.85,.6,.7,.8,.85,.8,.7,.65,.65,.55,.3])
        lowerwall=(X>=887)*(X<=1290)*smooth((Y-lower+1.6)/1.9)*smooth((lower+extension+1.25-Y)/1.6)
        whole_wall=np.maximum(wall,.72*lowerwall)
        sole=whole_wall*(lift(.75,186)+field-11*smooth((t-.75)/.3)+.27*hpass)
        ledge=ss*shelf*(lift(.63,181)-seat)
        if method==3:
            # Thin shoe/skin contacts stay dark but the receiving shelf reads
            # one step lighter than even strap A, the lightest strap.
            ledge+=ss*shelf*(9-6*spot(1046,385,29,4))
            straps-=a*4.6
        permitted=lowerwall>0
    else:
        permitted=np.zeros_like(wall,dtype=bool)
    if method==1:
        # Wider tonal range at the turns and stronger off-white fibers.
        tone=gaussian_filter(v,1.1)
        sole+=ws*wall*(np.clip(1.3*(v-tone),-8,8)+5*(1-t))
        straps+=.12*straps*(v<120)-2.5*allleather*(v>155)
    total=sole+ledge+straps
    out=np.uint8(np.clip(np.rint(rgb.astype(float)+total[...,None]),0,255))
    changed=np.any(out!=rgb,axis=-1)
    allowed=((wall+shelf+a+b+c+d)>0)|permitted
    assert changed.any() and not np.any(changed&~allowed)
    return Image.fromarray(out),changed,total
recipes={
623:((1,0,0,0,0,0),0),624:((1,.95,0,0,0,0),0),
625:((1,.95,1,0,0,0),0),626:((1,.95,1,1,0,0),0),
627:((1,.95,0,0,1,1),0),628:((1,.95,1,1,1,1),0),
629:((1,.97,1,1,1,1),1),630:((1,.97,1,1,1,1),2),631:((1,1,1,1,1,1),3)}
V={n:paint(*p) for n,p in recipes.items()}
n=631
im,ch,total=V[n]
for nn,(i,k,delta) in V.items():
 print(nn,int(k.sum()),[round(float(np.mean(delta[m>.65])),1) for m in (wall,shelf,a,b,c,d)])
print('median values baseline and variant',
      [[round(float(np.median(val[m>.75])),1) for m in (wall,shelf,a,b,c,d)] for val in (v,np.asarray(im)@np.array([.213,.715,.072]))])
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda x: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',x)
bg='#f4ede3'
def cell(p,i,at,x,y,w,h):
    r=min(w/i.width,h/i.height)
    p.paste(i.resize((round(i.width*r),round(i.height*r)),Image.Resampling.NEAREST if at.startswith('Rojo') else Image.Resampling.BICUBIC),(x+(w-round(i.width*r))//2,y))
    ImageDraw.Draw(p).text((x+12,y-23),at,font=font(17),fill='#38291f')
P='PIE_SANDALIA_JERARQUIA_TONAL_'
allp=Image.new('RGB',(1260,1080),bg)
for k,(tag,i) in enumerate([('Original',ref),('618',base)]+[(str(k),v[0]) for k,v in V.items()]):
    cell(allp,i,tag,(k%3)*420,(k//3)*270+30,420,236)
allp.save(P+'VARIANTES.jpg',quality=89,optimize=True)
areas=[('Suela: punta y centro / Sole: toe and middle',(880,372,1142,431)),('Cinchas: empeine y cruce / Straps: instep and crossing',(924,255,1195,381)),('Talón: cuero y suela / Heel: leather and sole',(1164,234,1301,367)),('Tobillo / Ankle',(1118,175,1282,222))]
m=Image.new('RGB',(980,4*147),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate(areas):
    ImageDraw.Draw(m).text((12,row*147+4),name,font=font(17),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('618',base),(str(n),im),('Rojo / Changes',red)]):
        cell(m,i.crop(z),tag,k*245,row*147+52,245,88)
m.save(P+'MICRORRECORTES.png',optimize=True)
p=Image.new('RGB',(1100,745),bg)
for k,(tag,i) in enumerate([('Original',ref),('618',base),(str(n),im),('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    cell(p,i,tag,k%2*550,k//2*370+30,550,324)
p.save(P+'COTEJO.jpg',quality=93,optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
im.save(P+'ESTUDIO.png',optimize=True)
