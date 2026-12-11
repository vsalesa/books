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
# The reference informs placement and relative strength; input pixels never
# enter the painted layer. Keep graphite 128 as the base.
from scipy.ndimage import gaussian_filter
# Local nail axes read from the study. Deliberately unequal plate widths,
# slopes and curved ends. Each crease bends with that toe, rather than a
# common stencil. The figures are local working coordinates.
toe=[
 (910,344.5,9.3,4.0,.38,927,331,5.3,.24),
 (925,363.2,8.0,5.7,.54,934,351,6.2,.46),
 (950,374.2,7.8,5.5,.51,955,357.8,5.5,.56),
 (982,380.4,8.2,5.6,.41,986,367,6.1,.42),
 (1014,380.9,6.4,5.7,.48,1019.5,371,4.7,.53),
]
plates=np.zeros_like(X,dtype=float);folds=np.zeros_like(X,dtype=float);separators=np.zeros_like(X,dtype=float)
field_y,field_x=(Y,X)
def bend_field(x,y,dx,dy,k,end):
    v=Y-y-dy*(X-x)-k*(X-x)**2
    ramp=smooth((end-np.abs(X-x))/2.5)
    return (np.exp(-.5*((v-.15)/.62)**2)-.48*np.exp(-.5*((v-1.08)/.88)**2))*ramp
for i,(nx,ny,w,d,rot,cx,cy,extent,slope) in enumerate(toe):
    uu=(X-nx)*np.cos(rot)+(Y-ny)*np.sin(rot)
    vv0=(Y-ny)*np.cos(rot)-(X-nx)*np.sin(rot)
    l=(uu/(w+.20*vv0))**2+(vv0/d)**2
    inner=np.exp(-.5*((uu/(w*.65))**2+((vv0+.85)/(d*.68))**2))
    edge=np.exp(-.5*((l-.87)/.22)**2)*smooth((vv0+.3)/2.2)*smooth((w-np.abs(uu))/2.4)
    back=np.exp(-.5*((l-1.16)/.18)**2)*smooth((-.45-vv0)/2.1)*smooth((w-np.abs(uu))/2.1)
    plates+=(5.0+1.15*(i==0))*inner + (9.5-1.2*(i==4))*edge - (5.5+1.5*(i==1))*back
    for j in range((2,2,3,2,2)[i]):
        folds-=(12.5-2.0*j)*bend_field(cx+(.8-.29*i)*j,cy+2.55*j,0,slope,
                                      (-.033,-.027,-.034,-.04,-.05)[i],extent*(1-.18*j))
# Slender change of plane following descending oblique toe joints, with
# reduced strength at the ends. Preserve the underlying cast/contact shadow.
for x0,y0,sy,sl,weight in [(917,349,12,-.54,8.5),(939,359,12,-.58,10.2),(967,371,13,-.65,11.4),(1005,378,9,-.60,9.9)]:
    dx=X-x0-sl*(Y-y0)
    env=np.exp(-.5*((Y-y0)/sy)**2)*smooth((Y-330)/5)*smooth((390-Y)/3.3)
    separators+=env*(-weight*np.exp(-.5*(dx/1.26)**2)+.32*weight*np.exp(-.5*((dx-2.8)/2.4)**2))
gate=smooth((394-Y)/3.3)*smooth((Y-324)/5)*smooth((X-896)/8)*smooth((1041-X)/8)
def render(label,delta):
    b=np.uint8(np.clip(np.round(A+(gate*delta)[...,None]*[1,.98,.92]),0,255))
    assert np.array_equal(b[gate==0],A[gate==0])
    changed=np.any(A!=b,axis=-1)
    print(label,int(changed.sum()))
    return label,Image.fromarray(b)
def rebuild_plate(x,y,wx,hy,ang,lift,edge_strength):
    # One coherent nail plane, not an added outline. Reduce old enclosed
    # ring first, then replace it with a short oblique free edge and matrix.
    px=X-x; py=Y-y
    du=np.cos(ang)*px+np.sin(ang)*py
    dv=-np.sin(ang)*px+np.cos(ang)*py
    r=(np.abs(du/wx)**2.8+np.abs((dv+.11*du)/hy)**2.65)**(1/2.7)
    body=1-smooth((r-.70)/.40)
    base_luma=A.astype(float) @ np.array([.2126,.7152,.0722])
    old_ring=(smooth((r-.67)/.24)*(1-smooth((r-1.05)/.28)))
    underneath=gaussian_filter(base_luma,3.8)
    diminish=(underneath-base_luma)*old_ring*.74
    face=lift*(.38+.62*np.exp(-.5*((du/(wx*.84))**2+((dv+1.6)/(hy*.84))**2)))*body
    edge_at=hy*.72+.10*du-.032*du*du
    edge=edge_strength*np.exp(-.5*((dv-edge_at)/.75)**2)*smooth((wx*.88-np.abs(du))/2.4)
    turn=-6.5*np.exp(-.5*((dv-edge_at-1.6)/1.50)**2)*smooth((wx*.81-np.abs(du))/2.5)
    root=-4.5*np.exp(-.5*((dv+hy*.67)/1.25)**2)*smooth((wx*.78-np.abs(du))/2.0)
    return diminish+face+edge+turn+root
f2=rebuild_plate(925.2,363.4,8.65,5.25,.47,10,12)
f3=rebuild_plate(950.1,373.7,7.5,5.4,.51,12,13)
# Stronger limited key edges only; the two adjacent nail planes turn in
# different directions and are met by a narrow shaded skin plane.
f2_detail=rebuild_plate(925.2,363.4,8.35,5.08,.47,17,20)
f3_detail=rebuild_plate(950.1,373.7,7.7,5.31,.51,20,20)
light_over_skin=9*g(936,366,3.8,6.6,-.38)-11*g(943,369,3.5,6.5,-.4)
light_over_skin+=8*g(957,373,3.8,6.3,-.47)-12*g(963,376,3.2,6.7,-.38)
variants=[
 render('136 · uña: placa y borde',plates),
 render('137 · falanges: pliegues',folds),
 render('138 · separación sin contorno duro',separators),
 render('139 · nitidez por rasgo',.83*plates+.78*folds+.76*separators),
 render('140 · separar placa F2',f2),
 render('141 · dar plano a F3',f3),
 render('142 · dos placas sin aros',f2+f3),
 render('143 · dos placas + piel lateral',f2_detail+f3_detail+light_over_skin),
]
def sheet(entries,filename,compact=False):
    col=340 if compact else 280
    rows=(len(entries)+2)//3
    q=Image.new("RGB",(col*min(3,len(entries)),435*rows),"#f4ede3"); d=ImageDraw.Draw(q)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    def detail(im):return im.crop((892,329,1052,398)).resize((col-10,134),Image.Resampling.LANCZOS)
    for i,(name,im) in enumerate(entries):
        x=i%3*col+4;y=i//3*435
        d.text((x+3,y+3),name,fill='#38291f',font=font)
        q.paste(detail(im),(x,y+25))
        if i:
            d.text((x+3,y+163),'Original encima · 50 %',fill='#38291f',font=font)
            q.paste(Image.blend(detail(im),detail(aligned),.5),(x,y+187))
        q.paste(im.crop((870,329,1108,411)),(x,y+324))
        whole=(r if i==0 else im).copy()
        whole.thumbnail((236,23),Image.Resampling.LANCZOS)
        q.paste(whole,(x+(238-whole.width)//2,y+409))
    q.save(filename,quality=90,optimize=True)
sheet([('ORIGINAL',aligned),('CONTROL · GRAFITO 128',base),*variants],"PIE_MICRODETALLE_COTEJO_INTERNO.jpg")
if len(sys.argv)>4:
    idx=int(sys.argv[4])
    result=variants[idx][1]
    sheet([('ORIGINAL',aligned),('ANTES · GRAFITO 128',base),variants[idx]],"PIE_MICRODETALLE_SELECCION.jpg",True)
    diff=(np.asarray(result)!=A).any(axis=-1)
    output=Image.fromarray(np.dstack((np.asarray(result),np.uint8(255*diff))))
    output.crop((896,324,1041,394)).save("PIE_MICRODETALLE_CAPA.png")
