"""Full-foot construction overlay, no paint. Needs source, montage, local toe patch.
Usage: python cotejo_pie_completo.py original.png CUENCO_MONTAJE_SEPIA.ora PIE_DEDOS_CORRECCION_CAPA.png
"""
import ast
from io import BytesIO
from pathlib import Path
import sys
from zipfile import ZipFile
from PIL import Image,ImageDraw,ImageFont

with ZipFile(sys.argv[2]) as z:
    master=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
ref=Image.open(sys.argv[1]).convert('RGB').resize(master.size,Image.Resampling.LANCZOS)
patch=Image.open(sys.argv[3]).convert('RGBA')
candidate=master.copy();candidate.paste(patch,(886,314),patch)
tree=ast.parse((Path(__file__).parent/'boceto_cinco_dedos.py').read_text())
def data(key):
    return next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
                and any(isinstance(t,ast.Name) and t.id==key for t in n.targets))
# Current montage's rough construction lines. They are intentionally sparse,
# drawn by visual inspection; authoritative distinction: axes vs. painted edge.
body=[
    [(1129,179),(1115,204),(1095,230),(1059,246),(1023,262),(994,271),(954,297),(926,318),(900,334),(886,352)],
    [(1257,171),(1263,198),(1267,226),(1277,253),(1282,274),(1295,300),(1290,319),(1287,341),(1264,344),(1232,355)],
]
supports=[
    [(886,352),(861,377),(875,401),(903,413),(943,432),(1009,425),(1064,410),(1132,388),(1252,353),(1291,330)],
    [(883,381),(887,390),(904,398),(930,403),(974,414),(1020,407),(1065,396),(1126,380),(1230,352),(1292,326)],
]
strap_axes=[
    [(954,321),(981,295),(1000,282),(1045,284),(1081,286),(1085,318),(1082,341),(1080,357),(1068,371),(1056,380)],
    [(1074,299),(1101,289),(1134,295),(1163,308),(1182,318),(1193,335),(1204,350)],
    [(1120,187),(1155,198),(1201,217),(1254,220),(1271,218),(1277,204),(1279,192)],
]
B=(851,154,1320,453);W=B[2]-B[0];H=B[3]-B[1];S=2
# Registration is not a deformation: a single scale/rotation/translation
# brings the current support's front and rear anchors onto the reference.
c0=complex(879,383);c1=complex(1290,330)
r0=complex(882,387);r1=complex(1277,344)
z=(r1-r0)/(c1-c0)
def identity(x,y):return x,y
def align(x,y):
    p=(complex(x,y)-c0)*z+r0
    return p.real,p.imag

def draw_lines(im, overlay=False):
    m=Image.new('RGBA',(W*S,H*S))
    d=ImageDraw.Draw(m);f=align if overlay else identity
    def line(points,color,width):
        pts=[]
        for i in range(0,len(points)-1,3):
            p=points[i:i+4]
            for j in range(41):
                t=j/40;a=1-t;q=(a**3,3*t*a*a,3*t*t*a,t**3)
                x,y=f(*(sum(q[k]*p[k][dim] for k in range(4)) for dim in (0,1)))
                pts.append(((x-B[0])*S,(y-B[1])*S))
        d.line(pts,fill=color,width=round(width*S))
    colors=((152,54,46,194),(152,54,46,170),(50,99,113,166),(152,54,46,190)) if overlay else ((63,49,41,230),(90,72,61,230),(57,92,102,205),(72,54,46,230))
    for p in body:line(p,colors[0],1.28)
    for p in supports:line(p,colors[1],1.15)
    for p in strap_axes:line(p,colors[2],.80)
    line(data('footprint'),colors[3],1.06)
    for i,t in enumerate(data('digits')):
        if i:line(t['edge'] if i in (3,4) else t['edge'][:-3],colors[3],.72)
    if overlay:
        for pt in (r0,r1):
            x=(pt.real-B[0])*S;y=(pt.imag-B[1])*S
            d.ellipse((x-5,y-5,x+5,y+5),fill='#fbe0a4',outline='#633929',width=2)
    return Image.alpha_composite(im.convert('RGBA'),m).convert('RGB')

def crop(im):return im.crop(B).resize((W*S,H*S),Image.Resampling.LANCZOS)
imgs=[crop(ref),crop(candidate),draw_lines(Image.new('RGB',(W*S,H*S),'#f2ece4')),
      draw_lines(crop(ref),overlay=True)]
labels=['ORIGINAL','COPIA ACTUAL','BOCETO COMPLETO · PIE Y SANDALIA','SUPERPOSICIÓN · BORDE Y APOYO / EJES DE CORREAS']
width=1160;tile=(width-32)//2;th=round(tile*H/W)
p=Image.new('RGB',(width, 2*(th+40)+310),'#f4ede3')
d=ImageDraw.Draw(p);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for i,(lab,img) in enumerate(zip(labels,imgs)):
    x=12+i%2*(tile+8);y=10+i//2*(th+40)
    d.text((x,y),lab,font=font,fill='#473728')
    p.paste(img.resize((tile,th),Image.Resampling.LANCZOS),(x,y+23))
for i,(lab,img) in enumerate(zip(('ORIGINAL · CONJUNTO','COPIA · CONJUNTO'),(ref,candidate))):
    x=12+i*(tile+8);y=2*(th+40)+16
    d.text((x,y),lab,font=font,fill='#473728');p.paste(img.resize((tile,round(tile*img.height/img.width)),Image.Resampling.LANCZOS),(x,y+23))
p.save('PIE_BOCETO_COMPLETO_COTEJO.jpg',quality=82,optimize=True)
