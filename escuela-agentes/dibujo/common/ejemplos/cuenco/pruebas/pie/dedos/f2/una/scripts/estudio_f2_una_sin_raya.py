"""From prepared pie-correas staging: python SCRIPT original.png CUENCO_MONTAJE_SEPIA.ora PIE_F1_APOYO_CAPA.png."""
from pathlib import Path
src = Path('estudio_correa_a_flanco_independiente.py')
ns = {'__file__': str(src.resolve()), '__name__': '__main__'}
exec(src.read_text().split('\npanel=')[0], ns)
globals().update({k:v for k,v in ns.items() if not k.startswith('__')})
base = np.asarray(panels[3][1])
Y,X=np.indices(base.shape[:2])
x,y=X-979.5,Y-380.6
u=.944*x+.33*y
v=-.33*x+.944*y
F=base.astype(float)
# Remove the previous bright stripe by bridging study tones measured across it.
erase_center=1.5-.017*(u+1)**2
erase=smooth((10-np.abs(u))/4)*smooth((4-np.abs(v-erase_center))/2.7)*smooth((389-Y)/2)
def side(v_delta):
    w=erase_center+v_delta
    return np.stack([map_coordinates(F[...,k],[380.6+.33*u+.944*w,979.5+.944*u-.33*w],order=1,mode='nearest') for k in range(3)],axis=-1)
t=smooth((v-erase_center+4.0)/8.5)
bridge=side(-4.0)*(1-t[...,None])+side(4.5)*t[...,None]
knocked=F*(1-erase[...,None])+bridge*erase[...,None]
p,q=u+.4,v+5
# A broad-lit plate with unequal falloffs; no closed rim drawn around it.
w=(q-.12*p-.017*np.maximum(p,0)**2)
plate=smooth(1-(p/7.9)**2-(w/4.5)**2)
near=smooth((7.5-np.abs(p))/3)*np.exp(-.5*((w-2.8)/.85)**2)*smooth((p+4)/6)
zone=(erase>0)|(plate>0)|(near>.004)
variants=[('Original anclado',aligned),('452 · Control',Image.fromarray(base))]
for label,amount,dim in [('533 · Retirar raya',0,0),('534 · Faceta proximal',18,3),('535 · Faceta y canto parcial',20,8)]:
    change=(amount*plate*(.77-.17*np.clip(p/6,-1,1))-dim*near)*(zone)
    arr=np.uint8(np.clip(np.rint(knocked+change[...,None]),0,255))
    assert np.array_equal(arr[~zone],base[~zone])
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
sheet.save('PIE_F2_UNA_SIN_RAYA_COTEJO.jpg',quality=84,optimize=True)
