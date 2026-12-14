"""F1 and F2 local value studies on sandal control 690."""
from pathlib import Path
import sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from scipy.ndimage import map_coordinates,gaussian_filter
s=Path(sys.argv[1]).resolve(); source_path=Path(sys.argv[2]); argv=sys.argv
i=s.parent/'imagenes';p=s/'estudio_sandalia_planos_de_asiento.py'
try:
    sys.argv=list(map(str,[p,i/'PIE_SANDALIA_JERARQUIA_TONAL_ESTUDIO.png',i/'PIE_SANDALIA_JERARQUIA_TONAL_COTEJO.jpg',s/'estudio_sandalia_jerarquia_tonal.py',s/'estudio_sandalia_ritmo_de_costura.py',s/'estudio_sandalia_cantos_y_cosido.py',s/'estudio_suela_canto_completo.py',s/'estudio_sandalia_planos_y_trama.py']))
    src=p.read_text();g={}
    exec(compile(src[:src.index('\nbest=int')],str(p),'exec'),g)
finally: sys.argv=argv
base=g['base']
source=np.asarray(Image.open(source_path).convert('RGB'))
y,x=np.indices((259,434),dtype=float)
xy=[237.47354+1.32193154*y+.03077790*x,1222.65518+1.3210791*x-.03008875*y]
ref=Image.fromarray(np.stack([map_coordinates(source[...,k],xy,order=1) for k in range(3)],axis=-1))
rgb=np.asarray(base,dtype=float);lum=np.array([.213,.715,.072])
A,B,C,D=[g[k] for k in ('A','B','C','D')]
leather=np.maximum.reduce((A,B,C,D))
def plane(poly,soft,gate=1):
    m=Image.new('L',base.size)
    ImageDraw.Draw(m).polygon([(x-876,y-175) for x,y in poly],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(soft)),float)/255*gate
# Anatomical order from the original: F1 is the wide toe nearest strap A
# on the right, F2 immediately left of it. The outer contours are not edited.
f1=plane([(1011,373),(1019,368),(1038,362),(1049,364),(1048,371),(1042,377),(1030,383),(1015,382)],0.8,leather==0)>.38
f2=plane([(975,370),(982,359),(992,354),(1007,354),(1007,362),(998,373),(987,383),(974,381)],.8,leather==0)>.42
f2=f2&~f1
side=plane([(1012,376),(1018,378),(1025,375),(1033,371),(1039,368),(1045,367),(1042,374),(1034,379),(1024,383),(1016,382)],1.9,f1)
bounce=plane([(1023,367),(1034,362),(1043,362),(1039,365),(1029,371),(1024,371)],1.6,f1)
fold=plane([(981,363),(984,362),(990,363),(994,365),(994,366),(988,365),(983,366),(981,366)],1.17,f2)
fold2=plane([(980,368),(982,366),(986,367),(988,368),(986,369),(983,369),(981,370)],.67,f2)
light=plane([(980,360),(986,359),(992,361),(992,362),(984,362),(980,362)],1.05,f2)
rng=np.random.default_rng(795);q=gaussian_filter(rng.standard_normal(f1.shape),.42);q=(q-q.mean())/q.std()
# Paper gaps reduce the deposition of the dark mark; they are not white
# noise painted onto the light areas, nor a repeated diagonal pattern.
grain=np.clip((q-.10)*.39,0,.68)
V={}
for n,(aa,bb,cc,dd) in {793:(1,0,0,0),794:(1,.9,0,0),795:(0,0,1.08,0),796:(1,.9,1.08,0),797:(1,.9,1.08,.88),798:(1.28,1.02,1.25,1.1)}.items():
    shadow=(-28*aa*side-20*cc*fold-11*cc*fold2)*(1-dd*grain)
    field=shadow+10*bb*bounce+8*cc*light
    out=np.uint8(np.clip(np.rint(rgb+field[...,None]*np.array([.99,1,1.04])),0,255)); ch=np.any(out!=rgb,axis=-1)
    assert not np.any(ch&~(f1|f2)) and not np.any(ch&(leather>0))
    V[n]=Image.fromarray(out)
    print(n,int(ch.sum()),[int((ch&q).sum()) for q in (f1,f2)],
          [round(float(np.median(out[q]@lum)),1) for q in (f1,f2)])
best=int(sys.argv[3]) if len(sys.argv)>3 else 797
im=V[best]
red=Image.composite(Image.new('RGB',base.size,'#d32130'),base,Image.fromarray(np.uint8(np.any(np.asarray(im)!=rgb,axis=-1))*255))
font=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
bg='#f4ede3'
def add(panel,img,label,x,y,w,h,near=False):
    rt=min(w/img.width,h/img.height)
    p=img.resize((round(img.width*rt),round(img.height*rt)),Image.Resampling.NEAREST if near else Image.Resampling.BICUBIC)
    panel.paste(p,(x+(w-p.width)//2,y))
    ImageDraw.Draw(panel).text((x+10,y-23),label,font=font(17),fill='#38291f')
def crop(img,b):return img.crop((b[0]-876,b[1]-175,b[2]-876,b[3]-175))
P='PIE_F1_F2_CONTACTOS_'
tiles=[('Original',ref),('690',base)]+[(str(k),v) for k,v in V.items()]+[('Superposición / Overlay 50 %',Image.blend(ref,im,.5))]
z=Image.new('RGB',(1260,((len(tiles)+2)//3)*270),bg)
for k,(tag,i) in enumerate(tiles):add(z,i,tag,(k%3)*420,(k//3)*270+30,420,236)
z.save(P+'COTEJO.jpg',quality=92,optimize=True)
m=Image.new('RGB',(880,390),bg)
for row,(name,box) in enumerate([('F1 · Dedo gordo / Big toe',(1003,350,1057,398)),('F2 · Segundo dedo / Second toe',(969,345,1022,394))]):
    ImageDraw.Draw(m).text((12,row*195+4),name,font=font(16),fill='#38291f')
    for k,(tag,i) in enumerate([('Original',ref),('690',base),(str(best),im),('Rojo / Changes',red)]):
        add(m,crop(i,box),tag,k*220,row*195+51,220,133,i is red)
m.save(P+'MICRORRECORTES.png',optimize=True); red.save(P+'CAMBIOS.png',optimize=True)
