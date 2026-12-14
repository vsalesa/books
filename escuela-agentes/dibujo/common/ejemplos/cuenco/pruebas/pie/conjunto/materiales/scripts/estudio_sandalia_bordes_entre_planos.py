"""Study interrupted plane boundaries in the sole and the B/D strap folds."""
from pathlib import Path
import math
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont

study,proof,masks,texture,edge,legacy,previous=map(Path,sys.argv[1:8])
original_argv=sys.argv
try:
    sys.argv=[str(previous),str(study),str(proof),str(masks),str(texture),str(edge),str(legacy),
              str(previous.with_name('estudio_sandalia_planos_y_trama.py'))]
    g={}
    src=previous.read_text()
    exec(compile(src[:src.index('\nbest=int')],str(previous),'exec'),g)
finally:
    sys.argv=original_argv
base=g['base']; ref=g['ref']; rgb=np.asarray(base,dtype=float); lighting=np.asarray(g['V'][716][0],dtype=float)
X,Y,wall,v,z,x,fat,smooth,top,shelf,bmask,dmask=(g[k] for k in ('X','Y','wall','v','z','x','fat','smooth','top','shelf','b_mask','d_mask'))

from scipy.ndimage import gaussian_filter,map_coordinates
# Review map: In the reference, the light side of the toe contains short
# overlapping faces, not one uninterrupted stripe. At the heel the returns
# are shorter and some edges disappear under the upper sole. B shows a
# short diagonal fold near its attachment, rather than a hard continuous
# boundary. Draw these bigger shapes on the study instead of sampling
# or overlaying the reference into paint.
def patch(points,blur=.64,flattened=False):
    w,h=base.size
    sc=3
    if flattened:
        canvas=Image.new('L',(w*sc,60*sc))
        ImageDraw.Draw(canvas).polygon([((x0-876)*sc,p*43*sc) for x0,p in points],fill=255)
        q=np.asarray(canvas.resize((w,60),Image.Resampling.LANCZOS),dtype=float)/255
        return map_coordinates(gaussian_filter(q,blur),[np.clip(v*43,0,59),X-876],order=1)
    canvas=Image.new('L',(w*sc,h*sc))
    ImageDraw.Draw(canvas).polygon([((x0-876)*sc,(y0-175)*sc) for x0,y0 in points],fill=255)
    return gaussian_filter(np.asarray(canvas.resize((w,h),Image.Resampling.LANCZOS),dtype=float)/255,blur)
def seg(pts,blur=.7): return patch(pts,blur,True)
# Upper face: keep three broad lights with unequal widths. Dark return
# shapes are staggered and do not reach the ground-contact shadow.
toe_hi=19*seg([(900,.19),(912,.14),(919,.20),(932,.17),(949,.21),(954,.35),(945,.37),(934,.32),(924,.41),(911,.32),(905,.36)]) \
      +17*seg([(960,.13),(975,.11),(983,.23),(992,.18),(1007,.25),(1019,.22),(1014,.35),(1000,.37),(991,.35),(977,.40),(966,.34)]) \
      +12*seg([(1029,.20),(1052,.17),(1069,.21),(1079,.32),(1063,.40),(1056,.34),(1048,.35),(1035,.42)])
toe_low=-25*seg([(908,.53),(919,.46),(928,.53),(939,.43),(952,.42),(953,.68),(943,.77),(935,.70),(925,.83),(913,.70)]) \
        -23*seg([(961,.47),(976,.45),(985,.53),(995,.45),(1008,.40),(1013,.63),(1000,.73),(990,.68),(977,.82),(966,.72)]) \
        -17*seg([(1031,.48),(1055,.42),(1066,.50),(1080,.42),(1084,.69),(1070,.79),(1056,.67),(1041,.78)])
heel_hi=17*seg([(1160,.27),(1174,.22),(1182,.27),(1196,.20),(1209,.25),(1204,.47),(1194,.40),(1180,.49),(1167,.42)]) \
       +25*seg([(1220,.18),(1233,.17),(1241,.24),(1254,.13),(1264,.23),(1277,.20),(1271,.41),(1261,.39),(1255,.47),(1240,.41),(1232,.49),(1227,.38)]) 
heel_low=-25*seg([(1165,.55),(1178,.59),(1187,.50),(1203,.57),(1218,.45),(1220,.62),(1209,.72),(1196,.73),(1184,.84),(1168,.76)]) \
         -26*seg([(1227,.53),(1242,.45),(1250,.55),(1262,.43),(1276,.42),(1279,.60),(1267,.71),(1258,.65),(1253,.75),(1240,.77)])
Bpool=patch([(1135,309),(1147,310),(1154,316),(1163,320),(1167,328),(1161,330),(1154,324),(1149,321),(1142,319),(1135,315)],.85)
Blean=patch([(1159,317),(1166,319),(1175,324),(1184,334),(1186,340),(1183,342),(1177,337),(1172,331),(1166,326)],.55)
Bfold=patch([(1148,311),(1154,311),(1164,317),(1173,327),(1175,331),(1170,327),(1160,322),(1152,319)],.95)
Dturn=patch([(1269,286),(1276,291),(1274,301),(1266,308),(1259,320),(1246,325),(1243,321),(1252,315),(1256,309),(1262,301),(1266,293)],1.05)
Dspark=patch([(1273,301),(1277,305),(1272,310),(1263,316),(1250,322),(1247,321),(1255,315),(1263,310)],1.20)
toe_scope=seg([(891,.03),(1086,.03),(1098,.64),(1077,.93),(895,.93)],1.2)
rear_scope=seg([(1148,.03),(1287,.03),(1295,.90),(1158,.92)],1.25)
# Partially take out the bright manufactured stripe before repainting.
# Copy local average from the same study side, not from the source image.
l=lighting@np.array([.213,.715,.072])
mute=gaussian_filter(l,1.5)-l
def render(t,h,b,d,sub,transfer):
    s1=(t*toe_scope+h*rear_scope)*wall
    s2=b*(bmask>0); s3=d*(dmask>0)
    # Copy only the matching study light areas into the corresponding
    # subpart; a shelf portion is included only for deliberate combined tests.
    routed=(s1>0)|(s2>0)|(s3>0)|((shelf>0)&bool(transfer))
    delta=t*wall*(toe_hi+toe_low)+h*wall*(heel_hi+heel_low)+sub*s1*mute
    delta+=b*bmask*(-25*Bpool-15*Blean+25*Bfold)+d*dmask*(-18*Dturn+22*Dspark)
    out=np.uint8(np.clip(np.rint(rgb+(lighting-rgb)*routed[...,None]+delta[...,None]*np.array([1.028,1,.95])),0,255))
    ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~routed)
    assert not np.any(ch&((g['A']>0)|(g['C']>0)))
    return Image.fromarray(out),ch
recipes={717:(1.,0,0,0,.7,0),718:(0,1.0,0,0,.65,0),719:(0,0,1.04,0,0,0),
         720:(1.03,1.06,1.08,.94,.85,1),721:(.87,.91,.86,1.13,.72,1),
         722:(1.21,1.13,1.29,.89,1.02,1)}
V={}
for n,args in recipes.items():
    V[n]=render(*args);im,ch=V[n];m=np.asarray(im)
    print(n,int(ch.sum()),[round(float(np.median(m[q>.70]@np.array([.213,.715,.072]))),2) for q in (shelf,wall,g['A'],g['B'],g['D'])])

best=int(sys.argv[8]) if len(sys.argv)>8 else 721
im,ch=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(ch)*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
P='PIE_SANDALIA_BORDES_ENTRE_PLANOS_'
p=Image.new('RGB',(1260,((len(V)+5)//3)*270),bg)
for k,(tag,i) in enumerate([('Original',ref),('690',base)]+[(str(k),v[0]) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]):
    add(p,i,tag,(k%3)*420,(k//3)*270+30,420,236)
p.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,630),bg)
for row,(name,(x1,y1,x2,y2)) in enumerate([('Punta / Toe',(884,377,996,432)),('B · Cruce / Crossing',(1091,282,1192,347)),('D y talón / D and heel',(1200,266,1294,370))]):
    ImageDraw.Draw(m).text((12,row*210+4),name,font=font(16),fill='#38291f')
    z=(x1-876,y1-175,x2-876,y2-175)
    for k,(tag,i) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,i.crop(z),tag,k*220,row*210+51,220,147,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True)
red.save(P+'CAMBIOS.png',optimize=True)
