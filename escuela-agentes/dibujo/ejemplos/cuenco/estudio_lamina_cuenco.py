"""Copia de estudio de la composición completa, dibujada sin imágenes de entrada."""
from io import BytesIO
import math, random, zipfile, xml.etree.ElementTree as ET
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageChops
W,H,S=1320,646,2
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
# Suelo y arrugas de fondo. Mantener el blanco del papel en el margen.
env=blank()
env=merge(env,rgb(146+cloud*.3+grain*.16,41*g(682,348,588,267)+23*g(413,239,378,107)))
def rockpath(d):
    for j in range(2850):
        x=rr.uniform(17,1304); y=rr.uniform(45,625); t=math.exp(-(((x-676)/590)**2+((y-358)/272)**2))
        a=rr.uniform(2,13); dx=rr.uniform(-1.5,2)
        mark(d,[(x,y),(x+a*.45,y+dx*.5),(x+a,y+dx)],rr.randrange(75,153),rr.uniform(16,54)*t,rr.uniform(.5,1.48))
    for j in range(330):
        x=rr.uniform(25,1300);y=rr.uniform(49,623);a=rr.uniform(1,7)
        mark(d,[(x-a,y),(x-a*.45,y-a*.6),(x+a*.78,y-a*.21),(x+a,y),(x+a*.27,y+a*.28)],rr.randrange(72,152),rr.uniform(13,60),rr.uniform(.42,1.22))
env=ink(env,rockpath)
cloth=[(86,414),(131,332),(215,305),(296,265),(369,250),(421,181),(491,150),(550,99),(581,150),(628,154),(686,141),(748,166),(802,144),(852,161),(917,211),(970,204),(1058,220),(1107,242),(1183,289),(1221,347),(1175,400),(1210,457),(1140,521),(1046,537),(987,553),(871,559),(767,587),(680,596),(592,572),(511,580),(436,533),(337,519),(271,478),(205,471),(151,458)]
ma=mask(cloth,1.25)
vv=190+24*g(270,385,146,65)+16*g(695,205,147,91)+37*g(503,550,179,73)+26*g(951,460,196,47)-35*g(539,159,62,69)-37*g(703,185,55,60)-25*g(284,465,99,47)-49*g(597,539,92,28)-21*g(1068,420,130,38)+grain*.13+cloud*.16+fiber*1.07
rug=rgb(vv,np.asarray(ma)*.94)
def fabric(d):
    for j in range(7300):
        x=rr.uniform(86,1220); y=rr.uniform(102,598); l=rr.uniform(1.7,10)
        wrinkle=math.sin((y-x*.26)*.043)+.6*math.sin(x*.038)
        if j%3: dx,dy=l,l*(.28+wrinkle*.26)
        else: dx,dy=l*.07+l*.29*wrinkle,l*.86
        mark(d,[(x,y),(x+dx*.46,y+dy*.46+rr.uniform(-.6,.6)),(x+dx,y+dy)],rr.choice([65,86,109,134,214,238]),rr.uniform(18,100),rr.uniform(.55,1.6))
rug=ink(rug,fabric,ma)
rug=lines(rug,[([(138,366),(218,341),(289,346),(354,348),(398,328)],76,82,2.1), ([(289,402),(357,414),(430,409),(497,430)],68,105,1.9), ([(444,535),(527,554),(589,548),(650,562),(709,572)],73,91,2.1), ([(815,194),(898,218),(943,253),(970,268)],76,85,1.8), ([(994,434),(1094,458),(1127,482),(1177,470)],70,75,1.6)])
def rimfringe(d):
    edge=cpts([(97,424),(150,456),(206,470),(270,476),(337,519),(436,531),(511,579),(591,573),(681,596),(767,588),(869,558),(985,554)])
    for i in range(len(edge)-1):
        xa,ya=edge[i];xb,yb=edge[i+1]; nn=max(1,round(math.hypot(xb-xa,yb-ya)*1.6))
        for j in range(nn):
            u=(j+rr.random())/nn;x=xa+u*(xb-xa);y=ya+u*(yb-ya)+rr.uniform(-3,4)
            L=rr.uniform(4,17);dx=rr.uniform(-8,3)
            mark(d,[(x,y),(x+dx*.7,y+L*.55),(x+dx,y+L)],rr.choice([66,87,135,212,236]),rr.uniform(30,124),rr.uniform(.56,1.5))
rug=ink(rug,rimfringe)
# Sombras bajo cada objeto separadas del sombreado de la tela.
shadows=rgb(72+grain*.12,87*g(632,477,249,21)+51*g(699,489,202,26)+90*g(225,268,114,31)+104*g(202,262,77,5)+75*g(978,541,109,23)+69*g(961,546,70,6)+85*g(1090,402,149,29)+65*g(948,398,63,8))
# Dos piedras con luces ásperas, no esferas lisas.
stone1=[(115,223),(128,192),(167,164),(212,149),(260,145),(300,161),(323,188),(318,213),(289,234),(247,252),(197,265),(147,261),(122,248)]
stone2=[(883,521),(895,482),(925,453),(966,446),(1008,450),(1041,470),(1066,505),(1054,526),(1012,543),(950,550),(907,542)]
stones=blank()
for q,cx,cy,rx in [(stone1,217,201,97),(stone2,974,491,96)]:
    qm=mask(q,.72)
    stones=form(stones,q,170,[(cx-25,cy-26,rx,40,58),(cx-76,cy-7,37,29,18)],[(cx+34,cy+48,107,24,71),(cx+75,cy+19,50,24,34)],.83,(.75,.39),.72)
    def spots(d):
        for j in range(1400):
            x=rr.uniform(cx-109,cx+108); y=rr.uniform(cy-63,cy+73); l=rr.uniform(1,7)
            yyj=rr.uniform(-2.2,2.2); mark(d,[(x,y),(x+l*.42,y+yyj-.7),(x+l,y+yyj)],rr.choice([72,101,132,205,238]),rr.uniform(15,107),rr.uniform(.5,1.85))
    stones=ink(stones,spots,qm)
stones=lines(stones,[([(118,231),(134,251),(173,263),(210,261),(252,251)],67,120,2.2), ([(890,519),(915,541),(950,547),(1003,539),(1033,530)],68,100,2.1)])
# Cuenco boca abajo. La dirección del trazo sigue el radio y cambia en el pie.
shell=[(391,428),(418,373),(450,326),(489,280),(528,244),(567,220),(623,211),(680,217),(730,241),(779,280),(827,332),(858,385),(875,437),(862,464),(827,479),(757,492),(687,499),(608,499),(534,491),(467,480),(419,469),(397,451)]
bm=mask(shell,.8)
body=178+44*g(691,324,213,150)+23*g(560,280,69,55)-43*g(438,420,72,109)-28*g(850,413,49,80)-50*g(636,496,274,25)+grain*.121+cloud*.137+fiber*1.03
bowl=rgb(body,np.asarray(bm)*.96)
def curvingwood(d):
    for j in range(3480):
        x=rr.uniform(393,874); y=rr.uniform(211,499)
        v=(y-232)/265; bend=(x-638)/248; ln=rr.uniform(3.1,38)
        dx=-ln*(.52-.26*v)-ln*.28*bend;dy=ln*(.67-.22*v)
        if j%4==0:dx,dy=ln*(.75+.17*bend),ln*bend*.23
        mark(d,[(x,y),(x+dx*.43,y+dy*.48+rr.uniform(-1.1,1.1)),(x+dx,y+dy)],rr.choice([56,76,108,124,193,221]),rr.uniform(15,86),rr.uniform(.50,1.47))
bowl=ink(bowl,curvingwood,bm)
def longerfibers(d):
    for j in range(193):
        x=rr.uniform(399,869);y=rr.uniform(226,482);v=(y-232)/265;bend=(x-638)/248
        L=rr.uniform(19,63); dx=-L*(.53-.29*v)-L*.37*bend;dy=L*(.77-.33*v)
        mark(d,[(x,y),(x+dx*.32,y+dy*.39),(x+dx*.66,y+dy*.77),(x+dx,y+dy)],rr.choice([64,104,197,225]),rr.uniform(15,70),rr.uniform(.64,1.36))
bowl=ink(bowl,longerfibers,bm)
footwall=[(551,183),(584,163),(619,155),(658,155),(694,164),(720,179),(719,206),(700,222),(659,234),(613,233),(572,225),(550,207)]
bowl=form(bowl,footwall,162,[(647,187,78,33,49),(578,181,28,21,24)],[(677,219,94,15,51)],.94,(.17,.92),1.25)
top=ell(635,176,81,27,-4)
tm=mask(top)
bowl=form(bowl,top,185,[(650,161,65,21,44)],[(588,190,52,13,39)],.95,(.98,.17),1.0)
def rings(d):
    for j in range(490):
        x=rr.uniform(551,717);y=rr.uniform(147,204); xx0=x-639; yy0=y-168
        l=rr.uniform(2,13); ang=math.atan2(yy0*2.7,xx0);dx=-math.sin(ang)*l;dy=math.cos(ang)*l*.36
        mark(d,[(x,y),(x+dx*.5,y+dy*.6),(x+dx,y+dy)],rr.choice([72,109,140,215,237]),rr.uniform(22,103),rr.uniform(.52,1.47))
bowl=ink(bowl,rings,tm)
bowl=lines(bowl,[(top[1:30],66,118,2.0), ([(556,203),(582,218),(617,222),(650,221),(693,211),(719,193)],67,123,2.2), ([(399,444),(430,467),(479,481),(551,490),(631,499),(706,497),(784,489),(842,475),(867,459)],58,112,2.3), ([(469,326),(499,292),(539,256),(561,244)],101,65,1.5)])
# Cuerda trenzada a mano: una sombra desplazada, un canto de luz y fibras que giran.
rope=[(477,499),(418,467),(375,435),(305,402),(255,408),(206,431),(154,417),(117,387),(134,360),(199,353),(254,363),(317,365),(364,350),(402,321),(436,291),(475,262),(508,218),(546,194),(576,201),(605,214),(639,220),(683,215),(714,199),(719,183)]
ropeim=blank()
pad=[(x+2,y+4) for x,y in rope]
ropeim=lines(ropeim,[(pad,63,106,11.3),(rope,77,188,8.8), ([(x,y-1.6) for x,y in rope],177,203,5.1)])
curve=cpts(rope)
def braid(d):
    xy=[]
    for i in range(len(curve)-1):
        a,b=curve[i],curve[i+1]
        lam=math.hypot(b[0]-a[0],b[1]-a[1]); count=max(1,round(lam/2))
        for j in range(count):
            xy.append((a[0]+j/count*(b[0]-a[0]),a[1]+j/count*(b[1]-a[1])))
    for j in range(0,len(xy)-2,2):
        x,y=xy[j];u,v=xy[j+2]; ux,uy=u-x,v-y; L=max(.1,math.hypot(ux,uy));nx,ny=-uy/L,ux/L
        mark(d,[(x-3.1*nx,y-3.1*ny),(x+ux*.4,y+uy*.4),(u+3.1*nx,v+3.1*ny)],73,rr.uniform(87,151),rr.uniform(.72,1.41))
        mark(d,[(x-.9*nx+ux*.16,y-.9*ny+uy*.16),(u+nx,v+ny)],216,rr.uniform(70,127),.9)
    for j in range(28):
        x,y=rope[0]; L=rr.uniform(6,23);dy=rr.uniform(-8,10)
        mark(d,[(x-8,y-5),(x+L*.3,y+dy*.55),(x+L,y+dy)],rr.choice([79,105,202,227]),rr.uniform(47,103),rr.uniform(.54,1.34))
ropeim=ink(ropeim,braid)
# Sandalia de frente oblicuo: pie, suela flexible y correas de cuero cosidas.
sand=blank()
sole=[(878,360),(903,337),(959,318),(1014,305),(1093,270),(1163,254),(1224,261),(1256,286),(1250,314),(1208,341),(1141,360),(1075,382),(1013,397),(946,403),(904,395),(882,382)]
sand=form(sand,sole,133,[(944,354,116,43,44)],[(1142,371,125,27,51),(950,405,105,19,46)],.96,(1,-.15),1.14)
leg=[(1120,7),(1310,7),(1288,56),(1265,107),(1250,164),(1242,217),(1236,265),(1207,306),(1168,324),(1129,323),(1096,312),(1056,330),(1024,348),(973,361),(925,357),(902,342),(905,329),(922,316),(959,306),(988,286),(1035,258),(1082,227),(1103,190),(1109,139),(1108,77)]
lm=mask(leg,.6)
skin=201+35*g(1157,92,118,121)+29*g(1045,305,122,45)-41*g(1240,231,51,140)-35*g(1090,250,86,44)-24*g(938,355,72,18)+cloud*.09+grain*.1+fiber*.8
sand=merge(sand,rgb(skin,np.asarray(lm)*.975))
def tights(d):
    for j in range(1690):
        x=rr.uniform(902,1310);y=rr.uniform(0,366); a=rr.uniform(2,14)
        mark(d,[(x,y),(x-a*.29,y+a*.48),(x-a*.38,y+a)],rr.choice([79,111,144,210,239]),rr.uniform(15,69),rr.uniform(.52,1.48))
sand=ink(sand,tights,lm)
toes=[
[(900,331),(907,316),(927,306),(946,311),(956,326),(950,344),(937,354),(916,354),(902,346)],
[(941,343),(951,324),(968,321),(983,329),(985,343),(975,357),(960,361),(945,353)],
[(974,352),(981,333),(996,329),(1011,338),(1012,351),(1003,361),(987,365),(976,361)],
[(1007,354),(1015,340),(1026,339),(1036,345),(1037,356),(1029,364),(1017,363)],
[(1034,354),(1041,343),(1052,345),(1057,351),(1051,362),(1042,364)]
]
for j,q in enumerate(reversed(toes)):
    x=sum(x for x,y in q)/len(q);y=sum(y for x,y in q)/len(q)
    sand=form(sand,q,208+j*.7,[(x+6,y-9,24,15,27)],[(x-2,y+12,32,8,35)],.58,(.65,.42),.50)
    sand=lines(sand,[([(x-6,y-2),(x-4,y-8),(x+5,y-9),(x+9,y-4)],108,97,1.25)])
strapA=[(969,311),(991,289),(1027,272),(1050,275),(1071,294),(1083,322),(1076,347),(1058,358),(1047,352),(1048,329),(1038,304),(1024,298),(999,309),(985,325)]
strapB=[(1096,179),(1123,184),(1154,192),(1185,196),(1220,189),(1250,180),(1249,203),(1226,218),(1176,226),(1130,211),(1104,202)]
strapC=[(1195,202),(1211,213),(1214,244),(1208,282),(1191,322),(1177,327),(1170,317),(1188,286),(1196,249),(1186,222)]
for q,cx,cy in [(strapA,1032,307),(strapB,1167,187),(strapC,1191,256)]:
    sand=form(sand,q,123,[(cx-5,cy-9,59,19,52)],[(cx+18,cy+26,53,24,42)],1.0,(.58,.78),1.1,1.7)
sand=lines(sand,[([(887,382),(921,394),(966,396),(1028,388),(1080,366),(1144,354),(1206,335),(1247,311)],62,146,2.8), ([(901,374),(936,383),(983,382),(1020,374)],203,102,1.6), ([(978,306),(1001,285),(1027,278),(1049,281),(1065,305)],195,111,1.4), ([(1103,187),(1141,198),(1180,207),(1210,207),(1241,194)],194,97,1.6)])
def stitches(d):
    for a,b in [(ell(1204,218,10,7,0),1), (cpts([(900,379),(943,389),(1003,383),(1045,370),(1091,358),(1147,345),(1202,326),(1235,310)]),3), (cpts([(974,308),(998,290),(1028,281),(1044,286),(1058,303)]),2)]:
        for i in range(0,len(a),b):
            x,y=a[i]; mark(d,[(x-1.6,y-.4),(x+.25,y+.6),(x+2.1,y-.2)],211,rr.uniform(85,165),1.38)
sand=ink(sand,stitches)
layers=[("Papel",paper),("Camino terroso",env),("Manta y flecos",rug),("Sombras de contacto",shadows),("Dos piedras",stones),("Cuenco volcado",bowl),("Cordel trenzado",ropeim),("Pie y sandalia",sand)]
out=paper.copy()
for _,im in layers[1:]:out=merge(out,im)
out.convert('RGB').save('ESCUELA_DIBUJO_CUENCO_COMPLETO.jpg',quality=93,optimize=True)
doc=ET.Element('image',w=str(W),h=str(H),name='Escuela de dibujo · lámina completa del cuenco',version='0.0.3'); st=ET.SubElement(doc,'stack')
with zipfile.ZipFile('ESCUELA_DIBUJO_CUENCO_COMPLETO.ora','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('mimetype','image/openraster',zipfile.ZIP_STORED)
    for j,(name,im) in reversed(list(enumerate(layers))):
        fn=f'data/layer{j}.png';ET.SubElement(st,'layer',{'name':name,'src':fn,'x':'0','y':'0','opacity':'1.0','visibility':'visible','composite-op':'svg:src-over'})
        b=BytesIO();im.save(b,'PNG');z.writestr(fn,b.getvalue())
    z.writestr('stack.xml',ET.tostring(doc,encoding='utf-8')); b=BytesIO();out.save(b,'PNG');z.writestr('mergedimage.png',b.getvalue())
