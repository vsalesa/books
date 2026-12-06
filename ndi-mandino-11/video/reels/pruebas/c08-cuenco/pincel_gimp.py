"""Prueba C08, desde un lienzo vacío: cada marca usa el pincel de GIMP."""
import math, os, random
from gi.repository import Gimp, Gegl, Gio

W,H=820,1000
img=Gimp.Image.new(W,H,Gimp.ImageBaseType.RGB)
nr=random.Random(107)
def col(c):
    rgb=[int(c[i:i+2],16) for i in (1,3,5)]
    l=sum(x*w for x,w in zip(rgb,(.2126,.7152,.0722)))
    return Gegl.Color.new("#"+"".join(f"{round(l+(x-l)*.32):02x}" for x in rgb))
def layer(n):
    l=Gimp.Layer.new(img,n,W,H,Gimp.ImageType.RGBA_IMAGE,100,Gimp.LayerMode.NORMAL)
    img.insert_layer(l,None,0)
    return l
paper=layer("Papel")
Gimp.context_set_background(col("#f3ebdb"))
paper.fill(Gimp.FillType.BACKGROUND)
wash=layer("Aguadas y sombras")
cloth=layer("Manta — trama a pincel")
wood=layer("Cuenco — pincel")
ink=layer("Lápiz y tramas")
Gimp.context_enable_dynamics(False)
pdb=Gimp.get_pdb()
count=0
def stroke(l,points,color="#4b4137",size=2,opacity=70,hard=55):
    global count
    Gimp.context_set_foreground(col(color))
    assert Gimp.context_set_brush_size(max(1.,size))
    assert Gimp.context_set_brush_hardness(hard/100.)
    Gimp.context_set_opacity(opacity)
    flat=[float(v) for t in points for v in t]
    assert Gimp.paintbrush_default(l,flat), "falló una pincelada"
    count+=1
def curve(ps):
    a=[ps[0]]+list(ps)+[ps[-1]]
    out=[]
    for j in range(len(a)-3):
        q=a[j:j+4]
        for k in range(9):
            t=k/9
            p=tuple(.5*((2*q[1][d])+(-q[0][d]+q[2][d])*t+(2*q[0][d]-5*q[1][d]+4*q[2][d]-q[3][d])*t*t+(-q[0][d]+3*q[1][d]-3*q[2][d]+q[3][d])*t*t*t) for d in (0,1))
            out.append(p)
    out.append(ps[-1])
    return out
def mark(l,ps,*args): stroke(l,curve(ps),*args)
# Veladuras bajas de camino; presión y opacidad se deciden por pincelada.
for j in range(14):
    y=621+j*9+nr.uniform(-12,12)
    mark(wash,[(86+nr.uniform(-26,61),y+18),(286,y-35),(534,y-18),(697-nr.uniform(-12,65),y+9)],"#9a8871",nr.uniform(37,103),nr.uniform(2,7),20)
for j in range(9):
    y=660+j*3
    mark(wash,[(231+j*8,y),(386,y-24),(530,y-11),(594-j*4,y+6)],"#645342",nr.uniform(18,46),nr.uniform(4,10),14)
# Trama de manta en perspectiva: las dos direcciones se quiebran en los pliegues.
def keep_poly(points):
    Gimp.context_set_antialias(True)
    Gimp.context_set_feather(False)
    assert img.select_polygon(Gimp.ChannelOps.REPLACE,[float(v) for p in points for v in p])
fabric=[(101,617),(178,590),(290,581),(404,554),(532,563),(675,582),(721,690),(583,739),(414,753),(302,738),(173,751),(118,719),(86,665),(101,617)]
keep_poly(curve(fabric))
for j in range(34):
    y=557+j*6.2
    mark(cloth,[(76,y),(223,y-19),(341,y+11),(457,y-9),(641,y+7),(730,y-9)],"#9a9286",nr.uniform(18,38),nr.uniform(7,15),20)
for j in range(920):
    x=nr.uniform(82,722); y=nr.uniform(547,760)
    offset=math.sin((x-180)/41)*math.exp(-((y-668)/31)**2)
    if j%2:
        ln=nr.uniform(2,13)
        p=[(x,y),(x+ln,y+offset*2-nr.uniform(-1,4))]
    else:
        ln=nr.uniform(3,10)
        p=[(x,y),(x+ln*.43+offset,y+ln)]
    stroke(cloth,p,nr.choice(["#756c60","#b1a597","#6a6056","#ede6d9"]),nr.uniform(.8,2.4),nr.uniform(9,43),nr.uniform(61,89))
Gimp.Selection.none(img)
mark(cloth,[(103,618),(181,593),(222,594)],"#72685a",1.3,52,66)
mark(cloth,[(158,742),(202,743),(265,735),(302,738),(338,746)],"#73685a",1.5,53,64)
for j in range(71):
    x=nr.uniform(153,625); y=741+math.sin(x/46)*8+nr.uniform(-4,4)
    stroke(cloth,[(x,y),(x+nr.uniform(-6,5),y+nr.uniform(3,14))],nr.choice(["#65594e","#eee7d9","#999187"]),nr.uniform(.75,1.8),nr.uniform(15,48),72)
# Contacto localizado, no una nube uniforme debajo del cuenco.
for j in range(12):
    y=657+j*.63
    mark(cloth,[(359+j*3,y),(412,y+7),(449,y+4),(472-j,y-1)],"#3d342d",nr.uniform(2,14),nr.uniform(11,25),64)

# Cuenco girado: borde elíptico oblicuo, casco y labio interior.
rim=[(243,420),(274,384),(344,370),(432,392),(510,444),(561,502),(565,544),(522,567),(453,558),(373,530),(297,489),(251,450),(243,420)]
under=[(243,420),(224,475),(235,536),(288,592),(371,632),(451,646),(504,615),(547,567),(565,544)]
left=[(246,453),(230,479),(241,531),(292,588),(373,628),(448,640)]
keep_poly(curve(rim[:7]+under[-2::-1]))
for j in range(47):
    t=j/46
    y=474+t*155
    x0=242+130*t*t
    x1=554-75*t*t
    mark(wood,[(x0,y-18),(x0+(x1-x0)*.33,y+15),(x0+(x1-x0)*.72,y+24),(x1,y+1)],nr.choice(["#a88663","#86694e","#9c7956","#bd9c74"]),nr.uniform(12,24),nr.uniform(13,27),31)
for j in range(650):
    x=nr.uniform(220,567); y=nr.uniform(406,657)
    t=(x-410)/180
    ln=nr.uniform(2,24)
    stroke(wood,[(x,y),(x+ln*.46,y+ln*t*.13),(x+ln,y+ln*t*.27)],nr.choice(["#625648","#746959","#cbbdac","#e0d6c6"]),nr.uniform(.8,2.2),nr.uniform(8,29),81)
Gimp.Selection.none(img)
keep_poly(curve(rim))
for j in range(25):
    t=j/24
    x=268+265*t
    y=420+103*t
    k=math.sin(math.pi*t)
    mark(wood,[(x,y-33*k),(x+18,y-25*k),(x+11,y+39*k),(x-3,y+43*k)],nr.choice(["#614c3a","#9b795a","#795b45"]),nr.uniform(8,24),nr.uniform(18,39),43)
for j in range(430):
    x=nr.uniform(239,569); y=nr.uniform(368,561)
    ln=nr.uniform(2,11)
    slope=(x-319)*.004+nr.uniform(-.19,.25)
    stroke(wood,[(x,y),(x+ln,y+ln*slope)],nr.choice(["#4b4035","#6a5a4a","#bdb0a0","#e7dfd1"]),nr.uniform(.8,1.7),nr.uniform(9,38),77)
Gimp.Selection.none(img)
# La luz toca el canto. Los tramos cortos no se cierran con una línea mecánica.
mark(ink,rim[:7],"#46392d",3.1,77,64)
mark(ink,rim[6:],"#49392d",3.5,73,53)
mark(ink,under,"#4c3a2a",3.1,73,60)
mark(ink,[(253,420),(291,390),(354,387),(424,406),(500,450),(545,500)],"#dac091",5,83,60)
mark(ink,[(273,457),(323,496),(393,532),(478,552),(535,539)],"#483529",3.3,78,57)
mark(ink,[(260,445),(280,464),(333,500),(422,539),(488,551)],"#ddc6a2",2.5,78,68)
mark(ink,[(344,624),(379,648),(428,659),(463,653),(474,642)],"#4e3b2c",3.2,68,57)
mark(ink,left,"#775c42",1.3,68,66)
# Veta del cuenco: la mano cambia la curvatura, el grosor y la densidad.
for j in range(67):
    t=nr.uniform(0,1)
    y=478+143*t
    x=nr.uniform(243+110*t*t,350+90*t*t)
    end=min(530-76*t*t,x+nr.uniform(24,122))
    if end>x+2:
        mark(ink,[(x,y),(x+(end-x)*.3,y+nr.uniform(8,19)),(x+(end-x)*.65,y+nr.uniform(12,21)),(end,y+nr.uniform(4,13))],nr.choice(["#4a3728","#72543f","#d5bb94"]),nr.uniform(.65,2.4),nr.uniform(19,58),73)
# Cordel tenso y las dos piedras: una ya pierde el apoyo.
mark(ink,[(142,606),(179,589),(214,569),(237,552),(264,568),(294,597),(321,594),(343,578)],"#65503a",3.2,77,71)
mark(ink,[(142,605),(179,588),(214,568),(237,551),(264,567)],"#c8a47a",1.05,81,75)
rocks=[[(104,620),(97,599),(115,581),(145,577),(172,588),(175,606),(152,620),(104,620)],[(576,586),(566,567),(574,547),(591,539),(615,545),(630,561),(619,579),(591,587),(576,586)]]
for rock in rocks:
    x=sum(x for x,y in rock)/len(rock); y=sum(y for x,y in rock)/len(rock)
    for j in range(8):
        d=nr.uniform(-14,14)
        mark(wash,[(x-16,y+d),(x,y+d-5),(x+18,y+d-1)],"#8d8071",nr.uniform(6,16),nr.uniform(23,43),48)
    mark(ink,rock,"#514437",nr.uniform(2,3.8),80,59)
    for j in range(14):
        a,b=nr.uniform(-20,17),nr.uniform(-12,12)
        stroke(ink,[(x+a,y+b),(x+a+nr.uniform(3,10),y+b+nr.uniform(-5,3))],"#7a6752",nr.uniform(.75,1.8),nr.uniform(18,54),74)
# Trazos de suelo: la concentración deja respirar el papel en torno al vuelco.
for j in range(122):
    x=nr.uniform(79,735)
    y=nr.gauss(693,37)
    s=nr.uniform(2,21)
    a=nr.uniform(-3,4)
    stroke(ink,[(x,y),(x+s,y+a)],"#655642",nr.uniform(.48,1.5),nr.uniform(7,29),81)
for ps in [[(597,526),(609,520),(624,518)],[(605,532),(616,529),(637,527)],[(173,570),(186,565),(201,560)]]:
    mark(ink,ps,"#7c6452",1.15,47,63)
n=img.get_layers()
assert len(n)==5 and count>2200,(len(n),count)
out=os.environ["ARTE_OUT"]
mode=Gimp.RunMode.NONINTERACTIVE
assert Gimp.file_save(mode,img,Gio.File.new_for_path(out+"/PINCEL_GIMP_C08.xcf"))
proc=pdb.lookup_procedure("file-png-export")
assert proc
cfg=proc.create_config()
for k,v in [("run-mode",mode),("image",img),("file",Gio.File.new_for_path(out+"/PINCEL_GIMP_C08.png"))]:
    cfg.set_property(k,v)
ret=proc.run(cfg)
assert ret.index(0)==Gimp.PDBStatusType.SUCCESS,ret.index(0)
print("GIMP_PINCEL_NATIVO",count,"CAPAS",len(n))
