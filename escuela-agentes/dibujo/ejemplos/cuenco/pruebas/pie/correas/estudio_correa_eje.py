from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import sys
ref, ora, layer = map(Path,sys.argv[1:4])
with ZipFile(ora) as z:
    master=Image.open(BytesIO(z.read('mergedimage.png'))).convert('RGB')
base=master.copy()
p=Image.open(layer).convert('RGBA')
base.paste(p,(886,314),p)
r=Image.open(ref).convert('RGB')
sx,sy=r.width/base.width,r.height/base.height
c0,c1=complex(879,383),complex(1290,330)
r0,r1=complex(882*sx,387*sy),complex(1277*sx,344*sy)
z=(r1-r0)/(c1-c0);off=r0-z*c0+z*complex(3,-4)
aligned=r.transform(base.size,Image.Transform.AFFINE,(z.real,-z.imag,off.real,z.imag,z.real,off.imag),resample=Image.Resampling.BICUBIC)
Y,X=np.mgrid[:base.height,:base.width]
def g(x,y,sx,sy,s):
    u=X-x;v=Y-y
    return np.exp(-.5*((u/sx)**2+((v-u*s)/sy)**2))
# Study one variable at a time on the same baseline (candidate 10).
patch=Image.open("PIE_F1_GRADIENTE_CAPA.png").convert("RGBA")
base.paste(patch,(896,349),patch)
nail=Image.open("PIE_F1_UNA_CAPA.png").convert("RGBA")
base.paste(nail,(904,332),nail)
sole=Image.open("PIE_F1_SUELA_CAPA.png").convert("RGBA")
base.paste(sole,(884,365),sole)
turn=Image.open("PIE_F1_GIRO_CAPA.png").convert("RGBA")
base.paste(turn,(896,349),turn)
join=Image.open("PIE_F1_F2_UNION_CAPA.png").convert("RGBA")
base.paste(join,(916,338),join)

plane=Image.open("PIE_F2_PLANO_CAPA.png").convert("RGBA")
base.paste(plane,(919,352),plane)


profile=Image.open("PIE_F3_PERFIL_CAPA.png").convert("RGBA")
base.paste(profile,(941,378),profile)

t=Image.open("PIE_F3_GIRO_CAPA.png").convert("RGBA")
base.paste(t,(940,373),t)

t=Image.open("PIE_F4_PERFIL_CAPA.png").convert("RGBA")
base.paste(t,(974,380),t)

t=Image.open("PIE_F4_F5_CONTACTO_CAPA.png").convert("RGBA")
base.paste(t,(969,387),t)

t=Image.open("PIE_F5_CURVA_CAPA.png").convert("RGBA")
base.paste(t,(1015,369),t)

t=Image.open("PIE_F5_UNA_CAPA.png").convert("RGBA")
base.paste(t,(1003,370),t)


shadow=Image.open("PIE_F5_PLANO_LARGO_CAPA.png").convert("RGBA")
base.paste(shadow,(1006,345),shadow)
from scipy.interpolate import PchipInterpolator
p=Image.open("PIE_SUELA_PLANTILLA_CAPA.png").convert("RGBA")
base.paste(p,(884,350),p)
A=np.asarray(base)
p=Image.open("PIE_F3_UNA_CAPA.png").convert("RGBA")
base.paste(p,(941,361),p)
A=np.asarray(base)
p=Image.open("PIE_CORREA_LENGUETA_CAPA.png").convert("RGBA")
base.paste(p,(1043,355),p)
A=np.asarray(base)
from scipy.ndimage import gaussian_filter
def smooth(v):
    v=np.clip(v,0,1); return v*v*(3-2*v)
left=PchipInterpolator([348,358,368,378,390],[982,978,975,971,976])(np.clip(Y,348,390))
right=PchipInterpolator([348,358,368,378,390],[1008,1006,1002,999,999])(np.clip(Y,348,390))
outline=PchipInterpolator([972,977,982,988,994,999],[386,390,392,392,390,385])(np.clip(X,972,999))
nail=((X-981.4)/6.7)**2+((Y-377.8)/6.9)**2
mask=(smooth((X-left-1.6)/3.3)*smooth((right-X-1.4)/3.7)*
      smooth((Y-351)/5.5)*smooth((outline-1.1-Y)/3.3)*smooth((nail-1)/.65))
rng=np.random.default_rng(864023)
def field(sy,sx):
    n=gaussian_filter(rng.normal(size=A.shape[:2]),(sy,sx))
    return np.clip(n/(n.std()+1e-8),-2.7,2.7)
small=field(.46,.51)
tooth=field(.83,1.05)
group=field(2.6,3.8)
coarse=field(1.48,1.72)
lead=field(1.00,1.6)
# Local representation of load and bare paper. Higher pressure fills more
# grain; an interrupted light touch leaves gaps instead of adding white noise.
pressure=np.clip(.18+.64*g(990,380,7.7,8.0,-.17)+.25*g(978,371,5.7,11,.24),0,1)
mid=g(988,366,8.7,9.3,-.48)
reflected=g(990,360,7.6,7.2,-.37)
def deposition(f, load, scale=1):
    grains=np.power(np.clip(.26+.32*f+.53*load,0,1.35),1.25)
    mean=gaussian_filter(grains,3)
    return (mean-grains)*scale
p=Image.open("PIE_PLANOS_DORSALES_CAPA.png").convert("RGBA")
base.paste(p,(939,324),p)
A=np.asarray(base)
p=Image.open("PIE_F4_PLACA_CAPA.png").convert("RGBA")
base.paste(p,(973,370),p)
A=np.asarray(base)
# Keep the selected dry graphite layer active as the control.
p=Image.open("PIE_GRAFITO_PAPEL_CAPA.png").convert("RGBA")
base.paste(p,(890,319),p)
A=np.asarray(base)
p=Image.open("PIE_MICRODETALLE_CAPA.png").convert("RGBA")
base.paste(p,(896,324),p)
A=np.asarray(base)
p=Image.open('PIE_CORREA_CONTINUIDAD_CAPA.png').convert('RGBA')
base.paste(p,(1041,356),p)
A=np.asarray(base)
# Sighted section endpoints, in the coordinates of the approximate
# overlay. Sighting at an occlusion uses the visible edges, not color.
ys=np.array([296,310,325,345,365,381,391])
ref_edges=np.array([[1048,1095],[1057,1101],[1063,1111],[1069,1119],[1069,1117],[1067,1113],[1060,1100]],float)
base_edges=np.array([[1029,1062],[1046,1069],[1057,1078],[1057,1084],[1048,1075],[1041,1062],[1041,1056]],float)
def construct(cweight,wweight,last,split):
    mid=base_edges.mean(1); goal=ref_edges.mean(1)
    # Compare bend shape after matching the two centre anchors.  At the
    # lower end keep the centre fixed, but bracketing changes are testable.
    offset=goal-mid
    bend=offset-np.interp(ys,[ys[0],ys[-1]],[offset[0],offset[-1]])
    mid=mid+cweight*bend
    width=np.diff(base_edges)[:,0]+wweight*(np.diff(ref_edges)[:,0]-np.diff(base_edges)[:,0])
    width[-1]=last
    split=np.interp(ys,[ys[0],365,ys[-1]],[split,split,.5])
    return np.stack((mid-width*split,mid+width*(1-split)),axis=1)
natural=construct(.85,.55,29,.5)
versions=[
 ('203 · eje sin ensanchar',construct(.85,0,15,.5)),
 ('204 · ancho y eje',natural),
 ('205 · descarga exterior',construct(.85,.55,29,.33))]
left,top,right,bottom=1022,280,1132,406
scale=2.8
dw,dh=round((right-left)*scale),round((bottom-top)*scale)
q=Image.new('RGB',(5*(dw+14)+8,800),'#f4ede3')
d=ImageDraw.Draw(q)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def detail(im):
    return im.crop((left,top,right,bottom)).resize((dw,dh),Image.Resampling.LANCZOS)
def liner(im,edges,amount=1.0,measure=False):
    layer=Image.new('RGBA',(dw,dh)); draw=ImageDraw.Draw(layer)
    yq=np.linspace(ys[0],ys[-1],270)
    for arr,col in ((edges[:,0],(218,52,30)),(edges[:,1],(218,52,30)),(edges.mean(1),(35,114,182))):
        xq=PchipInterpolator(ys,arr)(yq)
        draw.line([((x-left)*scale,(y-top)*scale) for x,y in zip(xq,yq)],fill=(*col,round(255*amount)),width=2)
    if measure:
        for i in (1,3,5):
            y=(ys[i]-top)*scale
            draw.line(((edges[i,0]-left)*scale,y,(edges[i,1]-left)*scale,y),fill=(255,225,65,215),width=1)
    tgt=detail(im).convert('RGBA');tgt.alpha_composite(layer)
    return tgt.convert('RGB')
for i,(name,edges) in enumerate([('ORIGINAL · borde observado',ref_edges),('CONTROL · borde observado',base_edges),*versions]):
    x=8+i*(dw+14)
    d.text((x,4),name,fill='#38291f',font=font)
    im=aligned if i==0 else base
    q.paste(liner(im,edges,1.0,True),(x,24))
    d.text((x,378),'Original sobre imagen · 50 %',fill='#38291f',font=font)
    q.paste(liner(Image.blend(base,aligned,.5),edges,.75).resize((dw,310),Image.Resampling.LANCZOS),(x,397))
    context=im.copy(); pd=ImageDraw.Draw(context)
    for arr in (edges[:,0],edges[:,1]):
        yq=np.linspace(ys[0],ys[-1],270); xq=PchipInterpolator(ys,arr)(yq)
        pd.line(list(zip(xq,yq)),fill=(218,52,30),width=2)
    sub=context.crop((896,240,1206,423)); sub.thumbnail((dw,61))
    q.paste(sub,(x+(dw-sub.width)//2,709))
    whole=r if i==0 else im
    whole=whole.copy(); whole.thumbnail((dw,24))
    q.paste(whole,(x+(dw-whole.width)//2,775))
    print(name,np.diff(edges,axis=1)[[1,3,5],0].round(1))
q.save('PIE_CORREA_EJE_COTEJO_INTERNO.jpg',quality=90,optimize=True)

# Editable guide in control canvas coordinates; no embedded reference.
def svgline(points,stroke):
    t=np.linspace(ys[0],ys[-1],128); x=PchipInterpolator(ys,points)(t)
    return '<polyline points="'+ ' '.join(f'{u:.2f},{v:.2f}' for u,v in zip(x,t))+'" fill="none" stroke="'+stroke+'" stroke-width="1"/>'
picked=versions[2][1]
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1320 646"><title>Boceto de estudio 205 · cara de la correa</title>'+''.join(svgline(points,stroke) for points,stroke in ((picked[:,0],'#da341e'),(picked[:,1],'#da341e'),(picked.mean(1),'#2372b6')))+'</svg>'
Path('PIE_CORREA_EJE_BOCETO.svg').write_text(svg,encoding='utf-8')
