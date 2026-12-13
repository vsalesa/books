"""From prepared pie-correas staging: python SCRIPT original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png."""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
base = np.asarray(panels[3][1])
# The control's nail lies lower than the reference; transfer value logic, not coordinates.
Y,X=np.indices(base.shape[:2])
x,y=X-979.5,Y-380.6
u=.944*x+.33*y
v=-.33*x+.944*y
mask=smooth((1-(u/11.2)**2-(v/6.6)**2)/.67)*smooth((Y-371)/3)*smooth((389-Y)/2)
def hill(x0,y0,rx,ry):
    return np.exp(-.5*((u-x0)**2/rx**2+(v-y0)**2/ry**2))
variants=[('Original anclado',aligned),('452 · Control',Image.fromarray(base))]
for label,plane,rim,turn in [('530 · Plano sin aro',10,0,0),('531 · Borde que se pierde',9,11,.2),('532 · Giro de la placa',9,8,.75)]:
    glare=hill(0,-.8,5,1.8)
    new_plane=hill(-1,-1.4,4,2.1)*np.clip(.88-turn*.12*u,.35,1.3)
    free_edge=np.exp(-.5*((v-3.1+.024*(u-1)**2)/.72)**2)*smooth((u+.4)/4)*smooth((9-u)/4)
    adjust=mask*(plane*new_plane-8*glare-rim*free_edge+rim*.28*hill(2,1.2,3.8,1.2))
    arr=np.uint8(np.clip(np.rint(base.astype(float)+adjust[...,None]),0,255))
    assert np.array_equal(arr[mask==0],base[mask==0])
    assert np.any(arr!=base)
    print(label,int(np.count_nonzero(np.any(arr!=base,axis=-1))))
    variants.append((label,Image.fromarray(arr)))
crop=(941,350,1015,403)
foot=(876,175,1310,434)
sheet=Image.new('RGB',(1260,820),'#f4ede3')
draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
for i,(label,m) in enumerate(variants):
    x,y=i%3*420+10,i//3*410
    draw.text((x+12,y+7),label,fill='#38291f',font=font)
    for j,q in enumerate([m,Image.blend(aligned,m,.5)]):
        sheet.paste(q.crop(crop).resize((190,152)),(x+10+j*196,y+40))
    draw.text((x+220,y+195),'50 %',fill='#38291f',font=font)
    sheet.paste(m.crop(foot).resize((290,173)),(x+58,y+226))
sheet.save('PIE_F2_UNA_PLANO_COTEJO.jpg',quality=84,optimize=True)
