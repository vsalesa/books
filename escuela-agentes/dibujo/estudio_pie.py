"""Estudio original de pie y sandalia; Python, Pillow y NumPy, sin imagen de entrada."""
from io import BytesIO
from pathlib import Path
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
toes=[
 # Farthest little toe, narrow & nearly occluded; increase length toward the first metatarsal.
 ([(115,303),(95,308),(67,318),(49,330),(42,339),(46,348),(56,350),(68,345),(89,336),(110,328),(126,313)],(53,338),[(48,334),(53,332),(57,334),(56,339),(51,342)]),
 ([(127,308),(110,313),(84,326),(67,339),(61,350),(64,359),(74,362),(87,357),(105,346),(123,333),(139,316)],(75,350),[(68,347),(73,344),(79,346),(78,351),(74,354)]),
 ([(146,317),(129,318),(109,330),(90,343),(81,357),(83,373),(94,378),(106,372),(125,357),(143,339),(154,325)],(99,360),[(88,356),(94,352),(102,354),(104,360),(98,366),(93,365)]),
 ([(163,326),(146,326),(130,335),(116,347),(105,362),(105,378),(116,386),(129,384),(144,372),(160,351),(173,331)],(121,369),[(112,364),(120,359),(128,360),(130,367),(125,375),(118,374)]),
 ([(190,329),(171,329),(156,338),(143,354),(134,369),(135,384),(145,390),(159,390),(172,382),(185,365),(194,343)],(152,372),[(141,370),(146,362),(155,360),(164,363),(164,372),(157,380),(149,379)])]
# The toe tips reach the nose of the sole. Gently move their distal geometry without disjoining the roots.
def tipwarp(poly,cy,sq=1):
 return [(x-14*min(1,max(0,(y-cy+24)/24))*sq,y+9*min(1,max(0,(y-cy+24)/24))) for x,y in poly]
# Narrow cast shadow below toes. Used only within the sole silhouette.
toemask=mask(bed)
s=merge(s,rgb(59+grain*.08,(106*g(106,383,67,13)+47*g(54,365,31,14))*np.asarray(toemask)/255))
for i,(poly,(cx,cy),nail) in enumerate(toes):
    poly=tipwarp(poly,cy,1.08+i*.018); nail=tipwarp(nail,cy,1.08+i*.018); cx-=11;cy+=8
    # Sombreado articulado: apoyo bajo los dedos y una luz distinta en cada falange.
    tone=[205,199,196,200,198][i]
    s=form(s,poly,tone,[(cx+3,cy-4,17+1.5*i,10,40),(cx+9,cy-19,13,8,19)],
           [(cx-3,cy+12,22,6,52),(cx-13,cy+4,8,12,28),(cx+10,cy-14,13,5,12)],.65,(.60,-.48),1.75,1.24)
    # La base de cada uña es blanda; en las menores apenas asoma el canto.
    s=form(s,nail,211+min(i,3)*2,[(cx+1,cy-4,9,5,12)],
           [(cx-4,cy+5,11,5,13)],.41,(.91,-.22),.30,1.18)
    edge=nail[1:4] if i in (0,1,3) else nail[:4]
    cut=nail[-3:] if i!=0 else nail[2:4]
    marks=[(edge,123,74+i*6,.83), (cut,230,101,.62),
           (poly[5:9],69,70+5*i,.89)]
    if i in (1,2,4): marks.append(([(cx+3,cy-14),(cx+7,cy-14+i*.55),(cx+10,cy-9)],116,77,.82))
    if i in (2,4): marks.append(([(cx+3,cy-10),(cx+7,cy-9),(cx+9,cy-6)],136,62,.68))
    if i>=1: marks.append((poly[3:6],81,71,.80))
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
for q,cx,cy in [(back,389,257),(cross,251,306),(front,175,309),(ankle,323,193)]:
    s=form(s,q,115,[(cx-14,cy-11,53,24,49),(cx+24,cy,30,18,24)],[(cx+17,cy+24,56,22,44)],1.05,(.59,.77),2.1,1.55)
paths=[
 [(89,321),(113,303),(142,289),(166,282),(181,286),(199,307),(211,331),(201,353),(185,377)],
 [(94,325),(116,316),(144,305),(161,306),(177,320),(182,337),(174,365),(176,383)],
 [(193,300),(229,295),(260,301),(287,315),(307,332),(318,347)],
 [(258,185),(280,189),(306,201),(336,211),(361,216),(383,214),(401,199)],
 [(385,229),(396,248),(401,271),(399,292),(386,310)],
 [(26,388),(59,403),(98,409),(141,407),(191,395),(255,375),(315,355),(368,339),(400,326)]]
def stitch(d):
 for k,pp in enumerate(paths):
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
