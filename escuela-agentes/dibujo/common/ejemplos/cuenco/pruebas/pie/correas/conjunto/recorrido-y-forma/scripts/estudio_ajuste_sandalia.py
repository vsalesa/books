"""Estudio original de pie y sandalia; Python, Pillow y NumPy, sin imagen de entrada."""
from io import BytesIO
from pathlib import Path
import argparse
_ARG=argparse.ArgumentParser(description='Isolate strap geometry or toe anatomy in the sandal study')
_ARG.add_argument('--mode',choices=('straps','toe-shape','toes','base'),default='straps')
_MODE=_ARG.parse_args().mode
import math, random, zipfile, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageChops
W,H,S=450,460,3
xx,yy=np.meshgrid(np.arange(W),np.arange(H))
rg=np.random.default_rng(863)
rr=random.Random(13793)
def noise(n):
    return np.asarray(Image.fromarray(rg.integers(10,247,(n,n),dtype=np.uint8)).resize((W,H),Image.Resampling.BICUBIC),float)-127
cloud,grain,fiber=noise(13),noise(125),rg.normal(0,1.8,(H,W))
def rgb(v,a=None,sep=1):
    return Image.fromarray(np.uint8(np.clip(np.stack([v+2.6*sep,v+.45*sep,v-3.1*sep,np.full(v.shape,255) if a is None else a],axis=2),0,255)),'RGBA')
def blank(): return Image.new('RGBA',(W,H))
paper=rgb(246+cloud*.043+grain*.020+fiber)
def cpts(q,loop=False):
    a=([q[-1]]+q+[q[0],q[1]]) if loop else ([q[0]]+q+[q[-1]])
    out=[]
    for i in range(len(a)-3):
        p,b,c,d=a[i:i+4]
        for j in range(10):
            t=j/10
            out.append(tuple(.5*(2*b[k]+(-p[k]+c[k])*t+(2*p[k]-5*b[k]+4*c[k]-d[k])*t*t+(-p[k]+3*b[k]-3*c[k]+d[k])*t*t*t) for k in (0,1)))
    out.append(q[0] if loop else q[-1])
    return out
def mask(q,blur=.53):
    im=Image.new('L',(W,H))
    ImageDraw.Draw(im).polygon(cpts(q,True),fill=255)
    return im.filter(ImageFilter.GaussianBlur(blur))
def mark(d,pts,g=75,a=100,w=1.5,soft=1):
    pts=cpts(pts)
    for i in range(len(pts)-1):
        p,t=pts[i],pts[i+1]; u=(i+.5)/(len(pts)-1)
        strength=(.37+.63*math.sin(math.pi*u)**.43)
        alpha=max(0,min(255,round(a*(.75+.25*strength)*rr.uniform(.88,1.10))))
        d.line([(p[0]*S,p[1]*S),(t[0]*S,t[1]*S)],(g+2,g,g-3,alpha),max(1,round(w*S*(strength if soft else 1))))
def ink(bg,fn,ma=None):
    im=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(im);fn(d)
    im=im.resize((W,H),Image.Resampling.LANCZOS)
    if ma is not None: im.putalpha(ImageChops.multiply(im.getchannel('A'),ma))
    return Image.alpha_composite(bg,im)
def merge(a,b): return Image.alpha_composite(a,b)
def ell(cx,cy,rx,ry,shear=0,steps=80):
    return [(cx+rx*math.cos(t),cy+ry*math.sin(t)+shear*math.cos(t)) for t in (math.tau*i/steps for i in range(steps))]
def g(cx,cy,rx,ry):
    return np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2))
def form(bg,q,value,lights=(),shade=(),texture=.78,slope=(1,.3),density=.55,sep=1):
    ma=mask(q); a=np.asarray(ma)
    v=value+cloud*.065+grain*.053+fiber*.78
    for cx,cy,rx,ry,amt in lights: v+=amt*g(cx,cy,rx,ry)
    for cx,cy,rx,ry,amt in shade: v-=amt*g(cx,cy,rx,ry)
    im=rgb(v,a*(.91+.08*texture),sep)
    x0,y0,x1,y1=ma.getbbox()
    def work(d):
        for j in range(round((x1-x0)*(y1-y0)*density*.020)):
            x=rr.uniform(x0,x1); y=rr.uniform(y0,y1)
            ln=rr.uniform(3,13)
            dx,dy=slope
            op=rr.randrange(10,70)*texture*(.52+.46*(x-x0)/max(1,x1-x0))
            mark(d,[(x,y),(x+ln*dx*.51,y+ln*dy*.51+rr.uniform(-1,1)),(x+ln*dx,y+ln*dy)],rr.randrange(65,154),op,rr.uniform(.55,1.55))
    return merge(bg,ink(im,work,ma))
def lines(bg,fragments):
    return ink(bg,lambda d:[mark(d,p,c,a,w) for p,c,a,w in fragments])
# Coordenadas de estudio (origen de composición x=870). Dedos hacia abajo-izquierda.
s=blank()
sole=[(10,371),(16,353),(39,339),(78,329),(125,313),(173,285),(236,260),(317,244),(379,251),(408,270),(419,302),(418,324),(389,343),(345,355),(301,370),(247,387),(196,406),(143,424),(91,430),(44,422),(18,405)]
bed=[(13,370),(23,352),(68,337),(111,323),(158,300),(232,273),(308,253),(364,252),(404,267),(416,287),(407,310),(374,330),(326,346),(285,360),(229,378),(171,395),(115,412),(66,410),(29,400),(12,390)]
s=form(s,sole,101,[(82,394,93,29,25),(335,315,110,25,26)],[(126,426,110,19,35),(401,324,49,21,28)],.88,(1,-.28),1.2,1.25)
s=form(s,bed,142,[(66,367,74,26,34),(193,359,110,37,29),(375,294,67,23,27)],[(320,307,76,21,43),(83,407,113,15,37)],.98,(1,-.2),1.25,1.25)
s=lines(s,[
 ([(17,385),(45,402),(91,411),(142,408),(203,390),(267,373),(326,352),(373,338),(412,315)],222,148,1.35),
 ([(20,397),(52,414),(92,419),(143,415),(206,399),(271,379),(330,359),(374,345),(414,326)],54,123,1.4),
 ([(25,406),(55,418),(102,425),(143,422),(186,410),(238,393),(298,375)],201,87,1.0)])
# Unified foot silhouette: bony shin, ankle, instep, and forefoot as one plane.
# Most distal toes are added from farthest to nearest; they join the forefoot under the front strap.
skin=[(292,-56),(352,-70),(419,-62),(455,-45),(436,30),(419,75),(405,122),(395,161),(393,192),(396,223),(404,258),(412,279),(405,302),(387,319),(360,322),(334,321),(307,332),(273,345),(240,356),(206,370),(166,386),(134,383),(110,373),(89,364),(72,350),(57,350),(44,344),(58,325),(82,310),(103,302),(122,288),(146,274),(170,265),(196,252),(216,238),(237,226),(251,205),(264,180),(270,151),(274,124),(275,95),(279,68),(286,39)]
skm=mask(skin,.45)
tone=202+29*g(306,86,62,107)+23*g(284,251,93,65)+28*g(226,292,97,46)+24*g(147,334,70,37)-45*g(402,206,35,102)-47*g(368,312,77,18)-37*g(263,222,70,27)-34*g(98,367,82,16)-18*g(326,20,78,27)+cloud*.043+grain*.049+fiber*.94
s=merge(s,rgb(tone,np.asarray(skm)*.99,1.55))
def skinlines(d):
 for j in range(3950):
    x=rr.uniform(44,447); y=rr.uniform(2,385); l=rr.uniform(2.4,11)
    # Shin striations straighter, dorsum fan toward toe rays.
    dx=-l*(.32 if y<190 else .55); dy=l*(.83 if y<190 else .48)
    c=rr.choice([77,103,127,162,210,231]);a=rr.uniform(19,70)
    mark(d,[(x,y),(x+dx*.44,y+dy*.57),(x+dx,y+dy)],c,a,rr.uniform(.45,1.2))
 for p,c,a,w in [
    ([(282,155),(280,179),(268,202),(246,227)],92,85,1.45),
    ([(312,208),(303,228),(281,244),(255,259)],234,129,2.1),
    ([(380,231),(384,254),(393,274),(392,290),(379,306)],75,94,1.6),
    ([(365,304),(347,306),(331,313),(314,322)],95,70,1.1),
    ([(216,273),(193,284),(174,300),(151,309)],115,95,1.35),
    ([(195,291),(179,310),(153,318),(121,325)],228,93,1.1)]: mark(d,p,c,a,w)
s=ink(s,skinlines,skm)
# Draw the toes as one forefoot with five overlapping, unequal rays.
# Coordinates are original observations translated to our own study, not traced.
toes=[
 ([(120,306),(97,312),(72,322),(52,334),(39,342),(33,351),(39,355),(49,355),(65,347),(91,335),(122,323)],(45,347),[(37,350),(40,345),(46,343),(50,344),(48,348),(42,351)]),
 ([(134,312),(113,317),(88,328),(67,341),(54,350),(49,358),(49,364),(57,369),(67,367),(78,360),(93,349),(113,340),(143,325)],(62,359),[(51,358),(55,351),(61,350),(67,352),(68,355),(62,362),(55,363)]),
 ([(150,317),(132,322),(109,334),(88,345),(74,356),(69,365),(71,375),(77,380),(86,379),(97,370),(109,357),(128,344),(159,329)],(82,368),[(71,367),(76,360),(83,356),(90,359),(92,363),(86,370),(80,374),(74,372)]),
 ([(171,319),(148,324),(126,337),(107,352),(93,366),(91,375),(93,386),(102,392),(113,391),(126,382),(137,368),(151,352),(175,336)],(107,380),[(96,377),(102,369),(108,365),(117,368),(119,374),(114,382),(108,386),(101,384)]),
 ([(201,322),(179,326),(157,338),(139,353),(125,365),(119,378),(121,390),(128,397),(142,398),(153,393),(161,384),(169,368),(184,351),(198,339)],(138,384),[(123,382),(128,373),(135,370),(144,371),(151,376),(151,383),(145,390),(137,392),(128,389)])
]
# Contact is narrow and shared; gaps increase only at genuinely separated tips.
toemask=mask(bed)
s=merge(s,rgb(59+grain*.08,(106*g(106,383,67,13)+47*g(54,365,31,14))*np.asarray(toemask)/255))
for i,(poly,(cx,cy),nail) in enumerate(toes):
    if _MODE in ('toe-shape','toes'):
        # The same forefoot stays put. Spread the visible digit tips and keep
        # their proximal ends in place; apply different reach to each digit.
        sx=[-5,-3,0,4,8][i]; sy=[-4,-3,-1,1,1][i]
        def tip(p):
            x,y=p; f=np.clip((y-cy+24)/28,0,1)
            return (x+sx*f, y + sy*f - (x-cx)*.11*f)
        poly=[tip(p) for p in poly]; nail=[tip(p) for p in nail]
        cx,cy=tip((cx,cy))
    t=[191,194,196,196,199][i]
    # Long phalange plane leads into the same metatarsal mass. No isolated bright dots.
    s=form(s,poly,t,[(cx+15,cy-21,23,11,30),(cx+5,cy-12,9,8,16)],
           [(cx+1,cy+10,17,7,46),(cx-10,cy+3,6,10,25)],.65,(.68,-.52),1.25,1.24)
    s=form(s,nail,t+12,[(cx+3,cy-6,9,5,13)],[(cx-4,cy+5,9,4,19)],.42,(.91,-.22),.29,1.18)
    # The cuticle is a lost edge, highlight is short; never outline the whole nail.
    marks=[(nail[1:4],124,73,1.06),(nail[-3:-1],235,93,.83)]
    # Short folds between the toes follow the rays, not a row of dark circles.
    gutter=[None,[(49,364),(48,358),(52,351),(63,343)],[(70,374),(69,366),(75,356),(85,349)],[(94,384),(92,376),(98,364),(110,355)],[(121,391),(119,382),(126,366),(139,356)]]
    if i>0:
        marks.append((gutter[i],79,96+i*6,1.43))
        marks.append(([(cx-4,cy+8),(cx+1,cy+10),(cx+7,cy+8)],76,82,1.15))
    if i in (2,3,4):
        k=2 if i==4 else 0
        marks.append(([(cx+7+k,cy-18),(cx+12+k,cy-15),(cx+15+k,cy-11)],100,114,1.21))
        if i!=3: marks.append(([(cx+11+k,cy-21),(cx+15+k,cy-18)],127,91,.87))
    if _MODE=='toes':
        # Cache proportions and replace the darkest long gutters with short,
        # soft occlusion near the joints. Narrow nail accents stay below them.
        marks=[(pts,tone,max(32,int(op*.77)),w) for pts,tone,op,w in marks]
        shade=(31*g(cx+6,cy+9,13,4)+18*g(cx-9,cy+4,7,5))*np.asarray(mask(poly))/255
        s=merge(s,rgb(81+grain*.08,shade))
        marks.append(([(cx+2,cy-17),(cx+7,cy-14),(cx+10,cy-11)],99,82,.94)) if i in (2,4) else None
    s=lines(s,marks)

import ast
# Estado de las pinceladas no modificadas, congelado en la primera práctica.
rr.setstate(ast.literal_eval(Path(__file__).with_name("pie_semilla_capas.txt").read_text()))
# The hem of the front strap occludes part of the forefoot; add its cast shadow before drawing the leather.
s=merge(s,rgb(68+grain*.10,(70*g(180,349,15,34)+41*g(124,320,31,12))*np.asarray(skm)/255))
# Straps curve around the foot; width contracts in perspective and margins carry fine stitching.
front=[(83,325),(102,304),(126,288),(150,279),(174,274),(192,286),(211,307),(221,333),(211,356),(195,377),(181,386),(172,381),(171,369),(180,346),(182,327),(175,310),(163,300),(151,298),(133,304),(113,314),(95,325)]
cross=[(179,300),(198,283),(235,282),(268,287),(291,301),(312,317),(325,341),(318,353),(303,346),(290,332),(276,328),(253,317),(225,312),(198,312)]
ankle=[(256,178),(271,166),(291,176),(315,184),(341,193),(363,197),(385,192),(394,182),(403,185),(408,199),(398,216),(380,226),(354,223),(325,216),(296,207),(267,195),(255,190)]
back=[(374,220),(388,219),(400,236),(408,254),(412,274),(411,297),(397,315),(380,326),(366,325),(366,316),(380,304),(391,287),(393,271),(389,250),(378,231)]
# Rework only the two instep straps. Preserve the original RNG position for
# the ankle, heel, sole stitching and tie; no collateral texture changes.
front_new=[(86,325),(98,310),(116,295),(138,284),(158,278),(173,276),(184,281),(195,294),(205,310),(214,328),(215,343),(208,358),(200,368),(189,379),(180,385),(176,381),(178,372),(183,361),(187,347),(189,332),(184,318),(178,308),(168,302),(154,299),(139,302),(121,309),(106,317),(94,325)]
cross_new=[(181,301),(196,288),(219,284),(244,286),(264,292),(283,302),(298,314),(309,329),(318,342),(319,348),(314,351),(309,345),(301,337),(291,331),(281,328),(268,320),(251,314),(232,311),(210,311),(198,313)]
def new_strap(layer,q,index):
    # Tighter grain and a continuous band of light over each rising arch.
    state=rr.getstate()
    rr.seed(31081+index)
    if index==0:
        l=[(218,289,44,12,32),(267,306,39,11,26),(300,328,21,10,12)]
        sh=[(237,314,48,9,24),(316,349,17,13,35)]
        folds=[([(254,294),(262,299),(265,303)],72,100,1.05), ([(286,307),(288,314),(293,319)],73,102,1.13), ([(306,331),(309,339),(313,343)],55,107,1.24)]
        sewn=[(194,300),(219,294),(245,296),(267,304),(288,316),(305,334)]
    else:
        l=[(124,299,36,13,28),(162,286,23,11,42),(190,308,22,18,24)]
        sh=[(174,301,55,7,23),(202,357,18,28,37),(181,382,12,9,29)]
        folds=[([(147,284),(153,289),(157,294)],74,91,1.17), ([(178,280),(180,284),(182,290)],76,97,1.21),
               ([(199,301),(199,307),(195,314)],66,109,1.26), ([(210,324),(208,331),(201,337)],64,88,1.21),
               ([(204,356),(201,361),(196,364)],61,107,1.28), ([(190,373),(185,377),(180,379)],61,103,1.3)]
        sewn=[(98,320),(115,309),(139,296),(158,291),(173,291),(187,305),(199,328),(202,342),(196,360),(185,375)]
    shell=form(blank(),q,127,l,sh,.85,(.6,.72),2.6,1.46)
    def marks(d):
        for points,tone,opacity,width in folds:
            mark(d,points,tone,opacity,width)
            mark(d,[(x+.8,y-1.6) for x,y in points],193,opacity*.72,width*.80)
        track=cpts(sewn)
        distance=2.
        for aa,bb in zip(track,track[1:]):
            xa,ya=aa; xb,yb=bb; seg=math.hypot(xb-xa,yb-ya)
            if seg<.001: continue
            while distance < seg:
                z=distance/seg; x=xa+z*(xb-xa); y=ya+z*(yb-ya)
                if rr.random()>.17:
                    nx=-(yb-ya)/seg; ny=(xb-xa)/seg
                    reach=rr.uniform(.55,1.45)
                    mark(d,[(x-reach*nx,y-reach*ny),(x+reach*nx+.4,y+reach*ny)],211,rr.uniform(67,131),rr.uniform(.62,1.2))
                distance+=rr.uniform(4.0,6.6)
            distance-=seg
        # A visible edge has segments; neither highlight nor stitch outlines all of it.
        qedge=q[3:9] if index==0 else q[3:12]
        mark(d,qedge,208,125,1.34)
    shell=ink(shell,marks,mask(q))
    # Fit the already shaded leather to a new shape without inventing a new
    # texture. Width is applied perpendicular to the local bending direction.
    if _MODE=='straps' and index==0:
        tilted=Image.new("RGBA",(W,H))
        for x in range(W):
            center=float(np.interp(x,[175,210,243,268,292,319],[302,297,298,305,319,346]))
            scale=float(np.interp(x,[174,204,243,272,306,321],[1.0,1.26,1.39,1.43,1.30,1.0]))
            rise=float(np.interp(x,[174,210,246,279,310,322],[0,-4,-6,-5,-3,0]))
            col=shell.crop((x,0,x+1,H)).transform((1,H),Image.Transform.AFFINE,
                    (1,0,0,0,1/scale,center-(center+rise)/scale),Image.Resampling.BICUBIC)
            tilted.paste(col,(x,0))
        shell=tilted
    elif _MODE=='straps':
        fitted=Image.new("RGBA",(W,H))
        for y in range(H):
            center=float(np.interp(y,[274,288,310,330,347,370,386],[159,178,190,201,202,191,181]))
            growth=float(np.interp(y,[274,291,307,328,345,369,386],[1.0,1.08,1.20,1.48,1.64,1.72,1.71]))
            offset=float(np.interp(y,[274,286,303,324,347,372,386],[4,6,9,10,9,12,12]))
            local=np.arange(W,dtype=float)
            blend=np.clip((local-133)/47,0,1)
            blend=blend*blend*(3-2*blend)
            forward=local+blend*((local-center)*(growth-1)+offset)
            assert np.all(np.diff(forward)>0),y
            inverse=np.interp(local,forward,local)
            row=np.asarray(shell.crop((0,y,W,y+1)))[0]
            rr0=np.stack([np.interp(inverse,local,row[:,i]) for i in range(4)],axis=1)
            fitted.paste(Image.fromarray(np.uint8(np.rint(rr0))[None,:,:]),(0,y))
        shell=fitted
    rr.setstate(state)
    return merge(layer,shell)
for k,(q,cx,cy) in enumerate([(back,389,257),(cross,251,306),(front,175,309),(ankle,323,193)]):
    old=form(s,q,115,[(cx-14,cy-11,53,24,49),(cx+24,cy,30,18,24)],[(cx+17,cy+24,56,22,44)],1.05,(.59,.77),2.1,1.55)
    if k==1: s=new_strap(s,cross_new,0)
    elif k==2: s=new_strap(s,front_new,1)
    else: s=old
paths=[
 [(89,321),(113,303),(142,289),(166,282),(181,286),(199,307),(211,331),(201,353),(185,377)],
 [(94,325),(116,316),(144,305),(161,306),(177,320),(182,337),(174,365),(176,383)],
 [(193,300),(229,295),(260,301),(287,315),(307,332),(318,347)],
 [(258,185),(280,189),(306,201),(336,211),(361,216),(383,214),(401,199)],
 [(385,229),(396,248),(401,271),(399,292),(386,310)],
 [(26,388),(59,403),(98,409),(141,407),(191,395),(255,375),(315,355),(368,339),(400,326)]]
def stitch(canvas):
 discard=ImageDraw.Draw(Image.new('RGBA',(1,1)))
 for k,pp in enumerate(paths):
    d=discard if k<3 else canvas
    mark(d,pp,214,106,1.12)
    C=cpts(pp)
    carry=1.0
    for i in range(len(C)-1):
        xa,ya=C[i]; xb,yb=C[i+1]; delta=max(.00001,math.hypot(xb-xa,yb-ya))
        while carry<delta:
            u=carry/delta; x=xa+u*(xb-xa); y=ya+u*(yb-ya)
            nx=-(yb-ya)/delta; ny=(xb-xa)/delta
            mark(d,[(x-1.6*nx,y-1.6*ny),(x+.25,y),(x+1.6*nx+.4,y+1.6*ny)],223,rr.uniform(108,186),1.05)
            carry+=rr.uniform(4.2,6)
        carry-=delta
s=ink(s,stitch)
knot=[(366,202),(374,194),(385,197),(390,207),(384,218),(376,222),(366,216)]
s=form(s,knot,154,[(375,202,18,11,45)],[(384,217,17,7,56)],1.05,(.3,.8),2.2,1.2)
t1=[(374,211),(369,232),(365,252),(363,272),(366,285),(372,279),(371,261),(374,243)]
t2=[(383,209),(390,224),(395,238),(398,258),(392,264),(387,255),(387,241),(382,228)]
s=lines(s,[(t1,65,191,4.2),(t2,72,168,4.0), ([(x-.8,y-.7) for x,y in t1],205,153,1.36), ([(x-.6,y-.5) for x,y in t2],202,146,1.25)])
full=Image.new('RGBA',(1320,646));full.alpha_composite(s,(870,0));full.save('PIE_CAPA_1320x646.png',optimize=True)
preview=paper.copy()
q=rgb(72+grain*.08,108*g(116,427,93,9)+83*g(273,398,151,35)+42*g(385,345,61,17))
preview=merge(merge(preview,q),s)
preview.convert('RGB').resize((900,920),Image.Resampling.LANCZOS).save('PIE_SANDALIA_ESTUDIO.jpg',quality=94,optimize=True)
